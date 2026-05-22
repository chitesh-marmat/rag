# main.py — Runs the full RAG pipeline end-to-end.
#
# Modes:
#   python main.py              → load docs/ folder, interactive query
#   python main.py --wiki       → load Wikipedia corpus (corpus.py), interactive query
#   python main.py --demo       → load docs/ folder, run 5 sample queries
#   python main.py --wiki --demo → Wikipedia corpus + 5 demo queries

import os
import sys

from preprocess import preprocess
from scorer import build_index, rank_paragraphs
from openai_call import ask_openai
from doc_loader import load_docs
from topics import DEMO_QUERIES

TOP_K = 3

DOCS_DEMO_QUERIES = [
    "What is retrieval-augmented generation and why is it useful?",
    "How does compound interest work and why does it matter for investing?",
    "What is the difference between fine-tuning and prompt engineering?",
    "How do index funds differ from actively managed funds?",
    "What is hallucination in LLMs and how can it be reduced?"
]


def print_header(mode):
    print("\n" + "=" * 50)
    if mode == "docs":
        print("  Doc Q&A Pipeline — Ask Your Own Documents")
    else:
        print("  RAG Pipeline — Wikipedia Knowledge Base")
    print("=" * 50 + "\n")


def load_corpus(use_wiki):
    """Load corpus from docs/ folder or from corpus.py (Wikipedia)."""
    if use_wiki:
        try:
            from corpus import CORPUS
            print(f"[*] Wikipedia corpus loaded: {len(CORPUS)} paragraphs\n")
            return CORPUS
        except ImportError:
            print("[!] corpus.py not found. Run: python scraper.py")
            sys.exit(1)
    else:
        print("[*] Loading documents from docs/ folder...")
        paragraphs = load_docs("docs")
        if not paragraphs:
            sys.exit(1)
        print(f"    Total: {len(paragraphs)} paragraphs loaded\n")
        return paragraphs


def run_pipeline(query, corpus, avl_trees, api_key):
    print(f"[1] Corpus: {len(corpus)} paragraphs")

    print(f"\n[2] Preprocessing query...")
    query_tokens = preprocess(query)
    print(f"    Tokens: {query_tokens}")

    print(f"\n[3] AVL tree index ready ({len(avl_trees)} trees).")

    print(f"\n[4] Scoring and selecting top-{TOP_K} paragraphs via heap...")
    top_results = rank_paragraphs(corpus, avl_trees, query_tokens, k=TOP_K)

    for rank, (score, para) in enumerate(top_results, start=1):
        preview = para[:80] + "..." if len(para) > 80 else para
        print(f"    #{rank}  Score={score:<3}  \"{preview}\"")

    context_paras = [para for score, para in top_results]

    if not api_key:
        print("\n[5] Skipping OpenAI call — OPENAI_API_KEY not set.")
        print("\n    Context that would be sent:")
        for i, para in enumerate(context_paras, start=1):
            print(f"\n    [{i}] {para}")
        print("\n[6] ── Final Answer ──")
        print("    (Set OPENAI_API_KEY to get a GPT response)")
        print("\n" + "=" * 50)
        return

    print("\n[5] Sending to OpenAI (gpt-3.5-turbo)...")
    answer = ask_openai(query, context_paras, api_key)

    print("\n[6] ── Final Answer ──")
    if answer:
        for line in answer.strip().split("\n"):
            print(f"    {line}")
    else:
        print("    (No answer returned from OpenAI)")

    print("\n" + "=" * 50)


def main():
    use_wiki = "--wiki" in sys.argv
    demo_mode = "--demo" in sys.argv

    print_header("wiki" if use_wiki else "docs")

    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    corpus = load_corpus(use_wiki)

    # build the AVL index once — reused across all queries
    print(f"[*] Building AVL trees for {len(corpus)} paragraphs (one-time)...")
    avl_trees = build_index(corpus)
    print("    Done.\n")

    demo_queries = DEMO_QUERIES if use_wiki else DOCS_DEMO_QUERIES

    if demo_mode:
        for i, query in enumerate(demo_queries, start=1):
            print(f"\n{'─' * 50}")
            print(f"  DEMO QUERY {i}: {query}")
            print(f"{'─' * 50}")
            run_pipeline(query, corpus, avl_trees, api_key)
    else:
        query = input("Enter your query: ").strip()
        if not query:
            print("No query entered. Exiting.")
            return
        run_pipeline(query, corpus, avl_trees, api_key)


if __name__ == "__main__":
    main()

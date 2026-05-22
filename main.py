# main.py — Runs the full RAG pipeline end-to-end.

import os
import sys

from corpus import CORPUS, DEMO_QUERIES
from preprocess import preprocess
from scorer import build_index, rank_paragraphs
from openai_call import ask_openai


TOP_K = 3


def print_header():
    print("\n" + "=" * 46)
    print("  RAG Pipeline — Data Extraction for LLMs")
    print("=" * 46 + "\n")


def run_pipeline(query, corpus, avl_trees, api_key):
    # Step 1 — corpus info
    print(f"[1] Corpus loaded: {len(corpus)} paragraphs")

    # Step 2 — preprocess the query
    print(f'\n[2] Preprocessing query...')
    query_tokens = preprocess(query)
    print(f"    Tokens: {query_tokens}")

    # Step 3 — AVL index already built before this call
    print(f"\n[3] AVL tree index ready ({len(avl_trees)} trees).")

    # Step 4 — score and rank paragraphs using the heap
    print(f"\n[4] Scoring and selecting top-{TOP_K} paragraphs via heap...")
    top_results = rank_paragraphs(corpus, avl_trees, query_tokens, k=TOP_K)

    for rank, (score, para) in enumerate(top_results, start=1):
        preview = para[:80] + "..." if len(para) > 80 else para
        print(f"    #{rank}  Score={score:<3}  \"{preview}\"")

    # Step 5 — send to OpenAI
    context_paras = [para for score, para in top_results]

    if not api_key:
        print("\n[5] Skipping OpenAI call — OPENAI_API_KEY not set.")
        print("\n    Context that would be sent:")
        for i, para in enumerate(context_paras, start=1):
            print(f"\n    [{i}] {para}")
        print("\n[6] ── Final Answer ──")
        print("    (Set OPENAI_API_KEY to get a GPT response)")
        print("\n" + "=" * 46)
        return

    print("\n[5] Sending to OpenAI (gpt-3.5-turbo)...")
    answer = ask_openai(query, context_paras, api_key)

    # Step 6 — print the final answer
    print("\n[6] ── Final Answer ──")
    if answer:
        for line in answer.strip().split("\n"):
            print(f"    {line}")
    else:
        print("    (No answer returned from OpenAI)")

    print("\n" + "=" * 46)


def main():
    print_header()

    api_key = os.environ.get("OPENAI_API_KEY", "").strip()

    # build the index once — reused across all queries
    print(f"[*] Building AVL trees for {len(CORPUS)} paragraphs (one-time)...")
    avl_trees = build_index(CORPUS)
    print("    Done.\n")

    # demo mode: python main.py --demo
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        for i, query in enumerate(DEMO_QUERIES, start=1):
            print(f"\n{'─' * 46}")
            print(f"  DEMO QUERY {i}: {query}")
            print(f"{'─' * 46}")
            run_pipeline(query, CORPUS, avl_trees, api_key)
    else:
        # interactive mode
        query = input("Enter your query: ").strip()
        if not query:
            print("No query entered. Exiting.")
            return
        run_pipeline(query, CORPUS, avl_trees, api_key)


if __name__ == "__main__":
    main()

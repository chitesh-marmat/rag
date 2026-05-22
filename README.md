# Doc Q&A — Ask Questions Over Your Own Documents

> **Branch:** `custom-doc-qa` — Drop in your own `.txt` or `.md` files and ask questions.
> The main branch (`main`) uses a scraped Wikipedia corpus instead.

A custom RAG (Retrieval-Augmented Generation) pipeline built from scratch — no LangChain,
no vector database, no embeddings. Just an **AVL tree**, a **min-heap**, and the OpenAI API.

---

## What It Does

You drop your own documents (notes, articles, research, book excerpts) into a `docs/` folder.
The pipeline reads them, indexes every word using an AVL tree, retrieves the most relevant
paragraphs for your query using a min-heap, and sends that context to GPT for a grounded answer.

```
docs/ folder
    │
    ▼
doc_loader.py — reads .txt / .md files, splits into paragraphs
    │
    ▼
scorer.py — builds one AVL tree per paragraph (word → frequency index)
    │
    ▼  user query → preprocess → score each paragraph → heap top-k
    │
    ▼
openai_call.py — sends top-k paragraphs + query to GPT-3.5-turbo
    │
    ▼
Final answer grounded in your documents
```

---

## Project Structure

```
rag_project/
├── doc_loader.py      # Reads files from docs/, splits into paragraphs
├── docs/              # Drop your .txt / .md files here
│   ├── ai_and_llms.txt           (sample — AI and LLM concepts)
│   └── investing_and_markets.txt (sample — investing and finance)
├── topics.py          # Wikipedia topic config (for --wiki mode)
├── scraper.py         # Builds Wikipedia corpus (optional)
├── corpus.py          # Auto-generated Wikipedia paragraphs (not in git)
├── preprocess.py      # Tokenize, clean, remove stopwords
├── avl_tree.py        # AVL tree: word-frequency index per paragraph
├── heap.py            # Min-heap: top-k paragraph selection
├── scorer.py          # Builds index, scores and ranks paragraphs
├── openai_call.py     # GPT-3.5-turbo API call
├── main.py            # Pipeline runner
├── requirements.txt
└── README.md
```

---

## Requirements

- Python 3.9+
- OpenAI API key (optional — pipeline retrieves and shows context even without it)

---

## Setup

```bash
git clone <repo-url>
cd rag_project
git checkout custom-doc-qa
pip install -r requirements.txt
```

Two sample documents are already in `docs/` — you can run immediately.

---

## How to Run

### Ask questions over your own documents (default)

```bash
python main.py
```

Drop any `.txt` or `.md` file into the `docs/` folder and it gets indexed automatically.

### Run with 5 pre-set demo queries

```bash
python main.py --demo
```

### Use the Wikipedia corpus instead (requires running the scraper first)

```bash
python scraper.py       # scrapes Wikipedia, writes corpus.py (~2 min)
python main.py --wiki
```

### Set your OpenAI API key

```bash
export OPENAI_API_KEY="sk-..."   # Mac / Linux
set OPENAI_API_KEY=sk-...        # Windows
```

Without a key, the pipeline still runs and shows the retrieved paragraphs. GPT step is skipped.

---

## Adding Your Own Documents

1. Save your content as a `.txt` or `.md` file
2. Drop it into the `docs/` folder
3. Run `python main.py` — it picks up all files automatically

**Works well with:**
- Exported Notion pages (copy-paste as `.txt`)
- Book/article notes you've written
- Research paper summaries
- Company or product documentation
- Any structured text you want to query

**Paragraph splitting rule:** the loader splits on blank lines (`\n\n`). Blocks shorter than
80 characters are ignored. Format your documents with blank lines between paragraphs for
best results.

**PDFs:** convert to text first (copy-paste, or use any PDF-to-text tool) then save as `.txt`.

---

## Example Output

```
==================================================
  Doc Q&A Pipeline — Ask Your Own Documents
==================================================

[*] Loading documents from docs/ folder...
  Loading: ai_and_llms.txt ... 15 paragraphs
  Loading: investing_and_markets.txt ... 15 paragraphs
    Total: 30 paragraphs loaded

[*] Building AVL trees for 30 paragraphs (one-time)...
    Progress: 30/30 trees built
    Done.

Enter your query: what is retrieval augmented generation and how does it reduce hallucination

[1] Corpus: 30 paragraphs

[2] Preprocessing query...
    Tokens: ['retrieval', 'augmented', 'generation', 'reduce', 'hallucination']

[3] AVL tree index ready (30 trees).

[4] Scoring and selecting top-3 paragraphs via heap...
    #1  Score=5    "Retrieval-Augmented Generation (RAG) is a technique that improves LLM..."
    #2  Score=4    "Hallucination is one of the key challenges with LLMs. It refers to the model..."
    #3  Score=2    "Prompt engineering is the practice of carefully crafting the input given to..."

[5] Sending to OpenAI (gpt-3.5-turbo)...

[6] ── Final Answer ──
    Retrieval-Augmented Generation (RAG) improves LLM responses by retrieving relevant
    text from an external knowledge base and passing it as context before generating
    an answer. This grounds the model's response in verified content rather than
    relying on knowledge from training, which directly reduces hallucination — the
    tendency of LLMs to confidently generate incorrect information.

==================================================
```

---

## Why This Exists

Most RAG tutorials use LangChain and FAISS in 15 lines. This project builds the retrieval
layer by hand:

- **AVL tree** indexes words per paragraph — O(log n) insert and lookup, self-balancing
- **Min-heap** selects top-k without sorting all paragraphs — O(n log k) vs O(n log n)

The goal is to understand what the frameworks abstract away, not just call them.
If you're learning about RAG, information retrieval, or DSA applied to real problems,
reading and modifying this codebase is more valuable than importing a library.

---

## Data Structures

### AVL Tree (`avl_tree.py`)
- One tree per paragraph, built at index time
- Nodes: `word`, `freq` (occurrence count), `height`, `left`, `right`
- Four rotation cases: LL, LR, RL, RR
- Search: O(log n) per query token

### Min-Heap (`heap.py`)
- Maintains a heap of size k as paragraphs are scored
- Each push: O(log k) — total: O(n log k)
- Tiebreaking via insertion counter — text strings never compared directly

---

## Possible Next Steps

- **PDF support**: use `pdfplumber` to read PDFs directly from `docs/`
- **Persistent index**: serialize AVL trees with `pickle` to avoid rebuilding each run
- **Semantic scoring**: combine frequency score with sentence-level embedding similarity
- **Web interface**: wrap in a 50-line Flask app for a browser UI
- **Multi-turn chat**: keep conversation history and pass it as additional context

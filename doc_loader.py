# doc_loader.py — Load paragraphs from your own documents in the docs/ folder.
# Supports: .txt, .md files
# To add a PDF: convert it to .txt first, then drop it in docs/

import os

SUPPORTED = [".txt", ".md"]
MIN_PARAGRAPH_LENGTH = 80   # ignore very short blocks (headings, blank lines)


def split_into_paragraphs(text):
    """Split raw text on blank lines and return non-trivial blocks."""
    blocks = text.split("\n\n")
    paragraphs = []
    for block in blocks:
        block = block.strip()
        # collapse internal newlines (e.g. wrapped lines in a .txt file)
        block = " ".join(block.split("\n"))
        if len(block) >= MIN_PARAGRAPH_LENGTH:
            paragraphs.append(block)
    return paragraphs


def load_file(filepath):
    """Read a single file and return its paragraphs."""
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    return split_into_paragraphs(text)


def load_docs(docs_folder="docs"):
    """Load all .txt and .md files from docs_folder. Returns flat paragraph list."""
    docs_folder = os.path.abspath(docs_folder)

    if not os.path.exists(docs_folder):
        print(f"  [!] docs/ folder not found at: {docs_folder}")
        print("  Create it and drop your .txt or .md files inside.")
        return []

    all_paragraphs = []
    files_loaded = 0

    for filename in sorted(os.listdir(docs_folder)):
        ext = os.path.splitext(filename)[1].lower()
        if ext not in SUPPORTED:
            continue

        filepath = os.path.join(docs_folder, filename)
        print(f"  Loading: {filename} ...", end=" ", flush=True)
        paras = load_file(filepath)
        all_paragraphs.extend(paras)
        files_loaded += 1
        print(f"{len(paras)} paragraphs")

    if files_loaded == 0:
        print(f"  [!] No .txt or .md files found in {docs_folder}")
        print("  Drop your documents there and re-run.")

    return all_paragraphs

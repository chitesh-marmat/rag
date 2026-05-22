# scorer.py — Build AVL-tree index for each paragraph and rank by query relevance.

from avl_tree import AVLTree
from preprocess import preprocess
from heap import get_top_k


def build_index(paragraphs):
    """Build one AVL tree per paragraph. Returns a list of AVLTree objects."""
    trees = []
    total = len(paragraphs)

    for i, para in enumerate(paragraphs):
        tree = AVLTree()
        tokens = preprocess(para)
        for token in tokens:
            tree.insert(token)
        trees.append(tree)

        # print progress every 50 paragraphs
        if (i + 1) % 50 == 0 or (i + 1) == total:
            print(f"    Progress: {i + 1}/{total} trees built")

    return trees


def score_paragraph(avl_tree, query_tokens):
    """Sum up how often each query word appears in the paragraph's AVL tree."""
    score = 0
    for token in query_tokens:
        score += avl_tree.search(token)
    return score


def rank_paragraphs(paragraphs, avl_trees, query_tokens, k=3):
    """Score all paragraphs and return the top-k as (score, text) list."""
    scored = []
    for i, para in enumerate(paragraphs):
        score = score_paragraph(avl_trees[i], query_tokens)
        scored.append((score, para))

    top_k = get_top_k(scored, k)
    return top_k

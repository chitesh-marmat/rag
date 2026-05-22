# heap.py — Min-heap for selecting top-k highest-scoring paragraphs.

import heapq

# We use a min-heap of size k.
# A min-heap keeps the *smallest* element at the top.
# When we push a new item and the heap exceeds k, we pop the smallest.
# After processing all paragraphs, whatever remains in the heap is the top-k largest scores.
# This way we never sort all N paragraphs — it runs in O(N log k) time.


def push_to_heap(heap_list, item, k, counter):
    """Push (score, text) onto heap using a counter as tiebreaker to avoid comparing text strings."""
    score, text = item
    # heap entry: (score, counter, text) — counter breaks ties so text is never compared
    heapq.heappush(heap_list, (score, counter, text))
    if len(heap_list) > k:
        heapq.heappop(heap_list)


def get_top_k(scored_paragraphs, k):
    """Return the top-k (score, text) pairs sorted from highest to lowest score."""
    heap_list = []

    for i, item in enumerate(scored_paragraphs):
        push_to_heap(heap_list, item, k, i)

    # sort descending by score; strip the counter before returning
    result = sorted(heap_list, key=lambda x: x[0], reverse=True)
    return [(score, text) for score, counter, text in result]

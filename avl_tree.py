# avl_tree.py — Self-balancing BST that stores word frequencies for a paragraph.


class Node:
    def __init__(self, word):
        self.word = word
        self.freq = 1       # how many times this word appears
        self.height = 1
        self.left = None
        self.right = None


class AVLTree:
    def __init__(self):
        self.root = None

    def _height(self, node):
        if node is None:
            return 0
        return node.height

    def _update_height(self, node):
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _balance_factor(self, node):
        # positive = left-heavy, negative = right-heavy
        return self._height(node.left) - self._height(node.right)

    def _rotate_right(self, z):
        y = z.left
        t3 = y.right

        y.right = z
        z.left = t3

        self._update_height(z)
        self._update_height(y)
        return y

    def _rotate_left(self, z):
        y = z.right
        t2 = y.left

        y.left = z
        z.right = t2

        self._update_height(z)
        self._update_height(y)
        return y

    def _rebalance(self, node):
        self._update_height(node)
        bf = self._balance_factor(node)

        # Left-Left case
        if bf > 1 and self._balance_factor(node.left) >= 0:
            return self._rotate_right(node)

        # Left-Right case
        if bf > 1 and self._balance_factor(node.left) < 0:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # Right-Right case
        if bf < -1 and self._balance_factor(node.right) <= 0:
            return self._rotate_left(node)

        # Right-Left case
        if bf < -1 and self._balance_factor(node.right) > 0:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def _insert(self, node, word):
        # standard BST insert
        if node is None:
            return Node(word)

        if word < node.word:
            node.left = self._insert(node.left, word)
        elif word > node.word:
            node.right = self._insert(node.right, word)
        else:
            # word already exists — just increment frequency
            node.freq += 1
            return node

        return self._rebalance(node)

    def insert(self, word):
        self.root = self._insert(self.root, word)

    def _search(self, node, word):
        if node is None:
            return 0
        if word == node.word:
            return node.freq
        elif word < node.word:
            return self._search(node.left, word)
        else:
            return self._search(node.right, word)

    def search(self, word):
        """Return how many times word appears in this paragraph (0 if not found)."""
        return self._search(self.root, word)

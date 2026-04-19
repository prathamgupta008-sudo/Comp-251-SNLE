# Trie data structure used for depot name autocomplete.


class TrieNode:
    """A single trie node. Holds a dictionary of child nodes keyed by
    character, plus a flag marking whether a word ends at this node."""

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    """Trie with insert, exact-match search, and prefix-based autocomplete."""

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        # Walk down the trie, creating new nodes for any missing characters.
        # At the end, flag the final node as the end of a word.
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word):
        # Return True only if the exact word was inserted
        node = self._walk_to(word)
        if node is None:
            return False
        return node.is_end

    def _walk_to(self, prefix):
        # Helper: walk down the trie following prefix; return the node we
        # end up at, or None if the prefix isn't in the trie at all.
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def starts_with(self, prefix):
        # Return a list of all inserted words that begin with prefix
        results = []
        start_node = self._walk_to(prefix)
        if start_node is None:
            return results

        # DFS from the prefix node, collecting every complete word
        self._collect(start_node, prefix, results)
        return results

    def _collect(self, node, current_word, results):
        # Recursive helper that gathers every word reachable from `node`
        if node.is_end:
            results.append(current_word)
        for char in node.children:
            child = node.children[char]
            self._collect(child, current_word + char, results)

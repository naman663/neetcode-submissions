class PrefixTree:

    def __init__(self):
        # nested dictionary
        self.trie = {}

    def insert(self, word: str) -> None:
        t = self.trie

        for c in word:
            # only add letters not already in dictionary
            if c not in t:
                t[c] = {}
            
            # drill down
            t = t[c]
        
        # mark with '.' for completion 
        t['.'] = '.'

    def search(self, word: str) -> bool:
        t = self.trie

        for c in word:
            if c not in t:
                return False

            t = t[c]
        
        return '.' in t


    def startsWith(self, prefix: str) -> bool:
        t = self.trie

        for c in prefix:
            if c not in t:
                return False
            
            t = t[c]
        
        return True

        
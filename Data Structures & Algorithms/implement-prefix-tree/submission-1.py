class TrieNode:
    def __init__(self,eow=False):
        self.children={}
        self.eow=eow
class PrefixTree:

    def __init__(self):
        self.root=TrieNode()
        
    def insert(self, word: str) -> None:
        node=self.root
        for char in word:
            children=node.children
            children[char]=children.get(char,TrieNode())
            node=children[char]
        node.eow=True

    def search(self, word: str) -> bool:
        node=self.root
        for char in word:
            children=node.children
            if char not in children:
                return False
            node=children[char]
        return node.eow
        
    def startsWith(self, prefix: str) -> bool:
        node=self.root
        for char in prefix:
            children=node.children
            if char not in children:
                return False
            node=children[char]
        return True
        
        
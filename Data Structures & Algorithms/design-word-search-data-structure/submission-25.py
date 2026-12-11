class TrieNode:
    def __init__(self):
        self.children={}
        self.eow=False
class WordDictionary:
    def __init__(self):
        self.root=TrieNode()
        
    def addWord(self, word: str) -> None:
        node=self.root
        for char in word:
            children=node.children
            children[char]=children.get(char,TrieNode())
            node=children[char]
        node.eow=True
    def dfs(self,node,i,word):
        if i==len(word):
            return node.eow
        char=word[i]
        children=node.children
        if word[i]!=".":
            return self.dfs(children[char],i+1,word) if char in children else False
        # "."
        res=False
        for child in children.values():
            res=(res or self.dfs(child,i+1,word))
        return res

    def search(self, word: str) -> bool:
        return self.dfs(self.root,0,word)

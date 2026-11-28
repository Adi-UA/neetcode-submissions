class Trie:
    def __init__(self,children=None,eow=False):
        self.children={} if not children else children
        self.eow=eow

class WordDictionary:
    def __init__(self,):
        self.root=Trie()
    def addWord(self,word):
        node=self.root
        for c in word:
            if c not in node.children:
                node.children[c]=Trie()
            node=node.children[c]
        node.eow=True
    def search(self,word):
        def dfs(node,i):
            if i == len(word):
                return node.eow
            char=word[i]
            if char in node.children:
                return dfs(node.children[char],i+1)
            elif char ==".":
                for child in node.children.values():
                    if dfs(child,i+1):
                        return True
            return False
        return dfs(self.root,0)
        

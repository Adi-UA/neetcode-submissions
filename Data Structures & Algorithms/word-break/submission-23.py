class TrieNode:
    def __init__(self):
        self.children={}
        self.eow=False
class TrieTree:
    def __init__(self):
        self.root=TrieNode()
    def createTree(self,wordDict):
        for word in wordDict:
            node=self.root
            for c in word:
                children=node.children
                children[c]=children.get(c,TrieNode())
                node=children[c]
            node.eow=True
    def search(self,s):
        node=self.root
        for char in s:
            if char not in node.children:
                return False
            node=node.children[char]
        return node.eow

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        trie=TrieTree()
        trie.createTree(wordDict)
        dp=[False]*len(s)
        t=max([len(w) for w in wordDict])
        for r in range(len(s)):
            for l in range(r,max(-1,r-t),-1):
                if trie.search(s[l:r+1]):
                    if (l-1>=0 and dp[l-1]) or l==0:
                     dp[r]=True
        return dp[-1]
        
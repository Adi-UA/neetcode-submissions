# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        p,q=min(p.val,q.val),max(p.val,q.val)
        def findLCA(root):
            nonlocal p,q
            if p<=root.val<=q:
                return root
            if root.val>p and root.val>q:
                return findLCA(root.left)
            return findLCA(root.right)
        return findLCA(root)
                
        
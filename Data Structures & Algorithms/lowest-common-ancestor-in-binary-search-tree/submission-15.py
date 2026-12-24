# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        p,q=sorted([p,q],key=lambda x: x.val)
        def findLCA(root,p,q):
            if p.val<=root.val<=q.val:
                return root
            if root.val>p.val and root.val>q.val:
                return findLCA(root.left,p,q)
            return findLCA(root.right,p,q)
        return findLCA(root,p,q)
                
        
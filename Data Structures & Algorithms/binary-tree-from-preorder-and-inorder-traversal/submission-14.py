class TreeNode:
    def __init__(self,val=None):
        self.val=val
        self.left=None
        self.right=None

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        root=TreeNode()
        seen_i=set()
        i=0
        def build(low,high):
            nonlocal i
            if i in seen_i or low>high or low <0 or high>len(preorder):
                return
            mid=inorder.index(preorder[i])
            root=TreeNode(inorder[mid])
            seen_i.add(i); i+=1
            root.left=build(low,mid-1)
            root.right=build(mid+1,high)
            return root
        
        return build(0,len(preorder)-1)

        
        
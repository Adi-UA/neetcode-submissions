class TreeNode:
    def __init__(self,val=None):
        self.val=val
        self.left=None
        self.right=None

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indices={val:i for i,val in enumerate(inorder)}
        root=TreeNode()
        self.pre_i=0
        def build(l,r):
            if l>r or l < 0 or r>len(preorder):
                return
            mid=indices[preorder[self.pre_i]]
            root=TreeNode(inorder[mid])
            self.pre_i+=1
            root.left=build(l,mid-1)
            root.right=build(mid+1,r)
            return root
        
        return build(0,len(preorder)-1)

        
        
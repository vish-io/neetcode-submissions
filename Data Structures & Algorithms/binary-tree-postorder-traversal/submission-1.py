# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        r = []
        
        def postord(node):
            if node is None:
                return
            postord(node.left)
            postord(node.right)
            r.append(node.val)
        postord(root)
        return r
        
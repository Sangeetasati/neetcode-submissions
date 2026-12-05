# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        h = []
        def fillh(root):
            if not root:
                return
            fillh(root.left)
            h.append(root.val)
            if len(h) == k:
                return
            fillh(root.right)
        
        fillh(root)
        return h[k-1]

        h = []
        def fillh(root):
            if not root:
                return
            fillh(root.right)
            h.append(root.val)
            if len(h) == k:
                return
            # fillh(root.left)
        
        fillh(root)
        return h[k]
        
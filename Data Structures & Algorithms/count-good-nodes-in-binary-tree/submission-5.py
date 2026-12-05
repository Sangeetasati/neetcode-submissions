# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # from collections import deque
        self.good_node = 0     
        def search(root, par):
            if not root:
                return
            if root.val >= par:
               self.good_node += 1
            par = max(par, root.val)
            search(root.left, par)
            search(root.right, par)
        search(root, root.val)
        return self.good_node





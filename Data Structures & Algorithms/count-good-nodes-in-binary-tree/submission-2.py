# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # from collections import deque
        good_node = []     
        def search(root, max_val):
            if not root:
                return
            if root.val >= max_val:
               good_node.append(root.val)
            max_val = max(max_val, root.val)
            search(root.left, max_val)
            search(root.right, max_val)
        search(root, root.val)
        return len(good_node)





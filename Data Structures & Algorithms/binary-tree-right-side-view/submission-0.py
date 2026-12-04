# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        from collections import deque
        res = []
        q = deque()
        q.append(root)

        while q:
            len_res = []
            for i in range(len(q)):
                node = q.popleft()
                if node:
                    len_res.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if len_res:
                res.append(len_res[-1])
        return res

        
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxx_sum = [-999999]
        def dfs(root):
            if not root:
                return 0
            leftmaxx = dfs(root.left)
            rightmaxx = dfs(root.right)
            leftmaxx = max(leftmaxx, 0)
            rightmaxx = max(rightmaxx, 0)

            maxx_sum[0] = max(maxx_sum[0], (root.val + leftmaxx + rightmaxx))
            return root.val + max(leftmaxx, rightmaxx)
            

        dfs(root) 
        return maxx_sum[0]
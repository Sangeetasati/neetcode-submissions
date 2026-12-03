# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        res = [True]
        def dfs( p: Optional[TreeNode], q: Optional[TreeNode]):
            if not p and not q:
                return 
            if (not p and q) or (not q and p):
                res[0] = False
                return
            if p.val != q.val:
                res[0] = False
                return
            dfs(p.left, q.left)
            if res[0] == False:
                return
            dfs(p.right, q.right)
        
        dfs(p, q)
        return res[0]
        
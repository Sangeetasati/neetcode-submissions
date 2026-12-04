# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        from collections import deque
        res = []
        q = deque()
        q.append(root)
        while q:
            qlen = len(q)
            val_level = []
            for i in range(qlen):
                root = q.popleft()
                if root:
                    val_level.append(root.val)
                    q.append(root.left)
                    q.append(root.right)
            if val_level:
                res.append(val_level)
        return res
                
            
            
            
        
            
        
            








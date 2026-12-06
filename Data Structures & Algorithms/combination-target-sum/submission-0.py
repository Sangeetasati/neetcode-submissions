class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        curr = []
        def dfs(i, curr, total):
            # 0, [2], 2
            # 0, [2,2], 4
            # 0, [2,2, 2], 6
            # 0, [2,2,2,2], 8
            # res = [2,2,2,2]
            # 1, [2,2,2], 8
            if total == target:
                res.append(curr.copy())
                return       
            
            if total > target or i==len(nums):
                return
            curr.append(nums[i])
            dfs(i, curr, total+nums[i])
            curr.pop()
            dfs(i+1, curr, total)

        dfs(0, [], 0)
        return res

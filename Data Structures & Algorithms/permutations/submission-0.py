class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr = []
        def dfs(i, curr):
            if len(curr) == len(nums):
                res.append(curr.copy())
                return
            if i == len(nums) or len(curr) > len(nums):
                return
            for j in range(len(nums)):
                if nums[j] in curr:
                    continue
                curr.append(nums[j])
                dfs(i+1, curr)
                curr.pop()

        dfs(0, [])
        return res
            


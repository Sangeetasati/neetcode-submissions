class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxx = nums[0]
        n = len(nums)
        dp = [nums[0]]
        for i in range(1, n):
            tmp = max(nums[i], nums[i]+dp[i-1])
            dp.append(tmp)
            maxx = max(maxx, dp[-1])
        return maxx


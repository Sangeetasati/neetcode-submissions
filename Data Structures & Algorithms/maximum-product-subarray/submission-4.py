class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxx = nums[0]
        maxx_left = 1
        maxx_right = 1
        n = len(nums)
        for i in range(n):
            if maxx_left == 0:
                maxx_left = 1
            if maxx_right == 0:
                maxx_right = 1
            maxx_left = maxx_left * nums[i]
            maxx_right = maxx_right*nums[n-1-i]
            maxx = max(maxx_left, maxx_right, maxx)
        return maxx

            
            





        
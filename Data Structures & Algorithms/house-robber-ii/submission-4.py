class Solution:
    def rob(self, nums: List[int]) -> int:
        # dp1 = [2,9,10,12]
        prev = 2, 9, 10
        curr =  9, 10, 12
        # dp2 = [9,9,12,15]


        # n = len(nums)
        # if n == 1:
        #     return nums[0]
        # if n == 2:
        #     return max(nums[0], nums[1])
        # dp1=[0]*n
        # dp2=[0]*n

        # dp1[0] = nums[0]
        # dp1[1] = max(nums[0], nums[1])

        # dp2[0] = 0
        # dp2[1] = nums[1]
        # dp2[2] = max(nums[1], nums[2])
        # for i in range(2, n-1):
        #     dp1[i] = max(dp1[i-2]+nums[i], dp1[i-1]) 
        # for i in range(3, n):
        #     dp2[i] = max(dp2[i-2]+nums[i], dp2[i-1])

        # return max(dp1[-2], dp2[-1])

        # constant space
        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])

        prev1 = nums[0]
        curr1 = max(nums[0], nums[1])
        
        for i in range(2, n-1):
            tmp1 = prev1
            prev1 = curr1
            curr1 = max((tmp1+nums[i]), curr1)

        prev2 = nums[1]
        curr2 = max(nums[1], nums[2])
        for i in range(3, n):
            tmp2 = prev2
            prev2 = curr2
            curr2 = max((tmp2+nums[i]), curr2)

        return max(curr1, curr2)

        


        
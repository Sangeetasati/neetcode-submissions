class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # prev = 0
        # curr = 0
        
        # for i in range(2, len(cost)+1):
        #     tmp = prev
        #     prev = curr
        #     curr = min(tmp+cost[i-2], curr+cost[i-1])

        # return curr
        n = len(cost) + 1
        dp = [0] * n

        if n == 0 or n==1:
            return 0
        dp[0] = 0
        dp[1] = 0

        for i in range(2, n):
            dp[i] = min( cost[i-2] + dp[i-2],  cost[i-1] + dp[i-1] )
        print(dp)
        return dp[-1]
        





        







        
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # # recursive
        # n = len(cost)
        # def helper(i):
        #     if i == 0:
        #         return 0
        #     if i == 1:
        #         return 0
        #     return min(
        #         cost[i-2] + helper(i-2), 
        #         cost[i-1]+ helper(i-1)
        #         )
        # return helper(n)

        # # Top Down Memo

        # n = len(cost)
        # cache = {0:0, 1:0}

        # def helper(i):
        #     if i in cache:
        #         return cache[i]
        #     else:
        #         cache[i] = min((helper(i-1)+cost[i-1]), (helper(i-2)+cost[i-2]))
        #         return cache[i]
        # return helper(n)

        # # Bottom up with loop
        # n = len(cost)
        # if n < 2:
        #     return 0
        # dp = [0] * (n+1)
        # for i in range(2, n+1):
        #     dp[i] = min(dp[i-2]+cost[i-2], dp[i-1]+cost[i-1])
        # return dp[n]

        # Constant Space
        n = len(cost)
        if n < 2:
            return 0
        prev = 0
        curr = 0
        for i in range(2, n+1):
            tmp = prev
            prev = curr
            curr = min(tmp+cost[i-2], prev+cost[i-1])
        return curr









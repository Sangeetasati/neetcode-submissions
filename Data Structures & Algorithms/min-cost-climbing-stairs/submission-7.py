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

        # Top Down Memo
        n = len(cost)
        # if n == 1:
        #     return 0
        # if n == 2:
        #     return min(cost[0], cost[1])
        cache = {0:0, 1:0}

        def helper(i):
            if i in cache:
                return cache[i]
            else:
                cache[i] = min((helper(i-1)+cost[i-1]), (helper(i-2)+cost[i-2]))
                return cache[i]
        return helper(n)


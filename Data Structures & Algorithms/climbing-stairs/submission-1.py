class Solution:
    def climbStairs(self, n: int) -> int:
        # self.curr = 0
        # def dfs(i):
        #     if n == i:
        #         self.curr += 1
        #         return
        #     if i > n:
        #         return
                
        #     dfs(i+1) or dfs(i+2)
        # dfs(0)
        # return self.curr


        prev = 1
        curr = 1

        if n == 0:
            return 1
        if n == 1:
            return 1

        for i in range(2, n+1):
            temp = prev
            prev = curr
            curr =  temp+curr
        
        return curr


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        def dfs(i,j):
            if i<0 or j<0 or i>=r or j>=c or grid[i][j] != 1:
                return 0
            grid[i][j] = 0
            return (1 + dfs(i+1, j) + dfs(i, j+1) + dfs(i-1, j) + dfs(i, j-1))

        r = len(grid)
        c = len(grid[0])
        maxx = 0
        for i in range(r):
            for j in range(c):
                maxx = max(maxx, dfs(i,j))
        return maxx



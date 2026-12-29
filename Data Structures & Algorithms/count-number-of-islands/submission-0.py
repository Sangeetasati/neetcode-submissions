class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(grid, r,c):
            if r>= rows or r<0 or c>= cols or c<0 or grid[r][c] == "0":
                return
            
            grid[r][c] = "0"
            dfs(grid, r+1, c)
            dfs(grid, r, c+1)
            dfs(grid, r-1, c)
            dfs(grid, r, c-1)



        rows = len(grid)  
        cols = len(grid[0])
        count = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1":
                    count += 1
                    dfs(grid, i,j)
        return count 
        



    
        
        
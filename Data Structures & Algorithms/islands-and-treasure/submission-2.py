class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
    #   # Recusive DFS
        # rows = len(grid)
        # cols = len(grid[0])
        # def dfs(i, j, dist):
        #     if i<0 or j<0 or i>= rows or j>= cols or grid[i][j] == -1 or grid[i][j] < dist:
        #         return
        #     grid[i][j] = dist
        #     dfs(i+1, j, dist+1)
        #     dfs(i, j+1, dist+1)
        #     dfs(i-1, j, dist+1)
        #     dfs(i, j-1, dist+1)


        # rows = len(grid)
        # cols = len(grid[0])
        # for i in range(rows):
        #     for j in range(cols):
        #         if grid[i][j] == 0:
        #             dfs(i,j, 0)

    # Iterative DFS
        # rows = len(grid)
        # cols = len(grid[0])
        # stack = [(i,j) for i in range(rows) for j in range(cols) if grid[i][j] == 0]
        # while stack:
        #     i,j = stack.pop()
        #     dist = grid[i][j]+1 
        #     for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        #         nr, nc = i + dr, j + dc
        #         if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] > dist:
        #             grid[nr][nc] = dist
        #             stack.append((nr, nc))
    
    # BFS
        import collections
        
        rows = len(grid)
        cols = len(grid[0])
        q = collections.deque((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 0)
        
        while q:
            i,j = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr = i + dr
                nc = j + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2147483647:
                    grid[nr][nc] = grid[i][j] + 1
                    q.append((nr, nc))







        

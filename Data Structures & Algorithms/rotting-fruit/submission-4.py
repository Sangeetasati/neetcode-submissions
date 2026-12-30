class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        import collections
        rows = len(grid)
        cols = len(grid[0])
        q = collections.deque((i,j) for i in range(rows) for j in range(cols) if grid[i][j] == 2)
        minutes = 0
        flag = False
        while q:
            flag = False
            for _ in range(len(q)):
                i, j = q.popleft()
                for r, c in ((0,1), (1,0), (-1, 0), (0, -1)):
                    nr, nc = i+r, j+c
                    if 0<=nr<rows and 0<=nc<cols and grid[nr][nc] == 1:
                        flag=True
                        grid[nr][nc] = 2
                        q.append((nr, nc))
            if flag: 
                minutes +=1
        q = collections.deque((i,j) for i in range(rows) for j in range(cols) if grid[i][j] == 1)
        if len(q)>0:
            return -1
        else:
            return minutes
                


        
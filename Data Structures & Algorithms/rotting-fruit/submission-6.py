class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        import collections
        rows = len(grid)
        cols = len(grid[0])
        FRESH = 0
        q = collections.deque()
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i,j))
                if grid[i][j] == 1:
                    FRESH += 1
        if FRESH == 0:
            return 0
        minutes = -1
        
        while q:
            minutes += 1
            for _ in range(len(q)):
                i, j = q.popleft()
                for r, c in ((0,1), (1,0), (-1, 0), (0, -1)):
                    nr, nc = i+r, j+c
                    if 0<=nr<rows and 0<=nc<cols and grid[nr][nc] == 1:
                        FRESH -=1
                        grid[nr][nc] = 2
                        q.append((nr, nc))

        if FRESH>0:
            return -1
        else:
            return minutes
                


        
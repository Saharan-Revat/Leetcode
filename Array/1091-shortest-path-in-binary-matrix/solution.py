class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n = len(grid)

        if grid[0][0] != 0 or grid[n-1][n-1] != 0:
            return -1
        if n==1:
            return 1
        que = deque([(0,0,1)]) # [x,y,len]
        dirs = [(0,1),(1,0),(-1,0),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]
        grid[0][0] = -1

        while que:
            x,y, steps = que.popleft()

            for di,dj in dirs:
                i,j = x+di, y+dj
                if 0<=i<n and 0<=j<n and grid[i][j]==0:
                    if i== n-1 and j==n-1:
                        return steps+1
                    que.append((i,j,steps+1))
                    grid[i][j] = -1

        return -1


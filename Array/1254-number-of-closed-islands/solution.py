class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        visit = [[-1]*n for _ in range(m)]

        def dfs(i,j):
            if i == 0 or i== m-1 or j==0 or j==n-1:
                return False
            
            visit[i][j] = 1
            dirs = [(-1,0),(1,0),(0,-1),(0,1)]

            res = True
            for x, y in dirs:
                di, dj = i+x, j+y
                if 0<=di<m and 0<=dj<n and grid[di][dj]==0 and visit[di][dj] == -1:
                    print(di,dj)
                    res &= dfs(di,dj)
            
            return res

            
        closedIslands = 0
        for i in range(m):
            for j in range(n):
                if visit[i][j] == -1 and grid[i][j]==0 and dfs(i,j):
                    closedIslands+=1
        
        return closedIslands

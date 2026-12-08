class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        
        adj = {}
        for i in range(n):
            for j in range(n):
                if isConnected[i][j]:
                    if i in adj:
                        adj[i].append(j)
                    else:
                        adj[i] = [j]


        vis = set()

        def dfs(i):
            if i in vis:
                return 
            vis.add(i)
            for j in adj[i]:
                dfs(j)
            return
        
        cnt = 0
        for i in range(n):
            if i not in vis:
                cnt += 1
                dfs(i)
        
        return cnt

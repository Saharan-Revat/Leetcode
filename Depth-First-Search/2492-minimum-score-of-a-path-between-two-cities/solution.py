class Solution:
    def minScore(self, n: int, roads: list[list[int]]) -> int:
        
        adj = defaultdict(list)

        for a,b,dist in roads:
            adj[a].append((b,dist))
            adj[b].append((a,dist))

        def dfs(i):
            nonlocal res
            if i in vis:
                return 
            vis.add(i)
            for nxt, dist in adj[i]:
                if dist < res:
                    res = dist
                dfs(nxt)
        
        res = float('inf')
        vis = set()
        dfs(1)

        return res

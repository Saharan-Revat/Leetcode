class Solution:
    def closestMeetingNode(self, edges: list[int], node1: int, node2: int) -> int:
        n = len(edges)
        dist1 = [-1] * n
        dist2 = [-1] * n
        dist1[node1] = 0
        dist2[node2] = 0
        
        cur = node1
        val = 1
        while edges[cur] != -1:
            nxt = edges[cur]
            if dist1[nxt] != -1:
                break
            dist1[nxt] = val
            cur = nxt
            val+=1 
        
        cur = node2
        val = 1
        while edges[cur] != -1:
            nxt = edges[cur]
            if dist2[nxt] != -1:
                break
            dist2[nxt] = val
            cur = nxt
            val+=1

        cur_min = float('inf')
        cur_idx = -1
        for i in range(n):
            if dist1[i] != -1 and dist2[i]!= -1:
                mx = max(dist1[i] , dist2[i])
                if mx < cur_min:
                    cur_min = mx
                    cur_idx = i
        
        return cur_idx

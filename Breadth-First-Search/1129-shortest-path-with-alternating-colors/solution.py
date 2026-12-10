class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]) -> list[int]:
        # We will use BFS as we have one starting point 0.
        # and we need to smallest path to reach every other point.
        # so at each level we will see if we reached so just add +1 and store in answer array.
        # Once we traverseed all the elements in que, we will return ans.

        # We just need to store the shortest path to reach that node, level an color.

        # ?? How do we store edges? 
        # adj = { a-> (b,blue) }

        red = defaultdict(list)
        blue = defaultdict(list)

        for i,j in redEdges:
            red[i].append(j)
        for i,j in blueEdges:
            blue[i].append(j)

        visit = set()

        ans = [-1] * n
        ans[0] = 0

        def bfs():
            pq = deque([(0,"BLUE",0), (0,"RED",0)])

            while pq:

                node, clr, val = pq.popleft()

                visit.add((node, clr))
                if ans[node] == -1:
                    ans[node] = val

                if clr == "BLUE":
                    for nei in red[node]:
                        if (nei,"RED") not in visit:
                            pq.append((nei,"RED",val+1))
                if clr == "RED":
                    for nei in blue[node]:
                        if (nei,"BLUE") not in visit:
                            pq.append((nei,"BLUE",val+1))


        bfs()
        return ans

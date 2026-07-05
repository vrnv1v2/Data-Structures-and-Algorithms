class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        graph=defaultdict(list)
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        res=[]
        mv=float("inf")
        for i in range(n):

            queue=deque([(i,0)])
            mv=0
            visited=set()
            visited.add(i)
            while queue:
                curr,depth=queue.popleft()
                mv=max(mv,depth)
                for c in graph[curr]:
                    
                    if c not in visited:
                        visited.add(c)
                        queue.append((c,depth+1))
            res.append((mv, i))
        min_val = min(pair[0] for pair in res)
        ans = []
        for height, root in res:
            if height == min_val:
                ans.append(root)
                
        return ans

            

        
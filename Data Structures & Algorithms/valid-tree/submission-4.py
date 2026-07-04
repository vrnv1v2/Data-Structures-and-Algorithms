from collections import deque, defaultdict

class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        graph=defaultdict(list)
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        queue=deque([(0,-1)])
        visited=set()
        visited.add(0)

        if len(edges)!=(n-1):
            return False
        while queue:
            curr,parent=queue.popleft()
            for c in graph[curr]:
                if c==parent:
                    continue
                if c in visited:
                    return False
                visited.add(c)
                queue.append((c,curr))
        return len(visited)==n
                
            
            

       
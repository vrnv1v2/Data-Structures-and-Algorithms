class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph=defaultdict(list)
        for (u,v), val in zip(equations,values):
            graph[u].append((v,val))
            graph[v].append((u,1.0/val))
        def answer(start: str, target: str) -> float:
            if start not in graph or target not in graph:
                return -1.0
            if start==target:
                return 1.0
            queue=deque([(start,1.0)])
            visited=set()
            visited.add(start)
            while queue:
                curr,prod=queue.popleft()
                if curr==target:
                    return prod
                for c,w in graph[curr]:
                    if c not in visited:
                        visited.add(c)
                        queue.append((c,prod*w))
            return -1.0
        ans = []
        for u, v in queries:
            ans.append(answer(u, v))
            
        return ans
        
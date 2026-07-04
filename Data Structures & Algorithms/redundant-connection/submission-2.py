class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph=defaultdict(list)
        def reach(start,target):
            queue=deque([start])
            visited=set()
            visited.add(start)
            while queue:
                curr=queue.popleft()
                if curr==target:
                    return True
                for c in graph[curr]:
                    if c not in visited:
                        visited.add(c)
                        queue.append(c)
            return False
        for u,v in edges:
            if reach(u,v):
                return [u,v]
            else:
                graph[u].append(v)
                graph[v].append(u)
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph=defaultdict(list)
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        count=0
        visited=set()
        for i in range(n):
            if i not in visited:
                count+=1
                visited.add(i)
                queue=deque([i])
                while queue:
                    curr=queue.popleft()
                    for c in graph[curr]:
                        if c not in visited:
                            visited.add(c)
                            queue.append(c)
        return count





        
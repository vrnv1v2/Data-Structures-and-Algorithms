class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph=defaultdict(list)
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        visited=set()
        count=0
        for node in range(n):
            if node not in visited:
                count+=1
                queue=deque([node])
                visited.add(node)
                while queue:
                    curr=queue.popleft()
                    for neigh in graph[curr]:
                        if neigh not in visited:
                            visited.add(neigh)
                            queue.append(neigh)
        return count


        
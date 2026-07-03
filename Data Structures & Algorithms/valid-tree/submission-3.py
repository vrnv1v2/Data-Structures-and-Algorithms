from collections import deque, defaultdict

class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        # 1. The Math Check Optimization
        # A valid tree with n nodes MUST have exactly n - 1 edges.
        if len(edges) != n - 1:
            return False
            
        # 2. Build the Adjacency List (The Network Map)
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
            
        # 3. Setup BFS Engine with Parent Tracking
        visited = set()
        # Queue stores pairs: (current_node, parent_node)
        # We start at node 0. Since it's the root, its parent is set to -1
        queue = deque([(0, -1)])
        visited.add(0)
        
        while queue:
            curr, parent = queue.popleft()
            
            for neighbor in graph[curr]:
                # TRAP CHECK: If neighbor is where we literally just came from, skip it!
                if neighbor == parent:
                    continue
                    
                # CYCLE CHECK: If we see a non-parent neighbor already visited, it's a loop!
                if neighbor in visited:
                    return False
                    
                # Otherwise, mark it as visited and add to queue
                visited.add(neighbor)
                queue.append((neighbor, curr))
                
        # 4. CONNECTIVITY CHECK
        # If no cycles were found, ensure we managed to reach every single node
        return len(visited) == n
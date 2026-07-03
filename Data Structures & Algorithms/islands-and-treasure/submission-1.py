class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]:
            return grid
        m=len(grid)
        n=len(grid[0])
        directions=[(-1,0),(1,0),(0,-1),(0,1)]
        queue = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j]==0:
                    
                    queue.append((i,j))
                    
        while queue:
            cr,cc=queue.popleft()
            for dr,dc in directions:
                nr=cr+dr
                nc=cc+dc
                while (0<=nr<m and 0<=nc<n and grid[nr][nc]==2147483647):
                                
                    grid[nr][nc] = grid[cr][cc] + 1
                    queue.append((nr, nc))
                            
                            
                        

        
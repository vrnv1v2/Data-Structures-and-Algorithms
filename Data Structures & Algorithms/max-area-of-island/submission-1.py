class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        m=len(grid)
        n=len(grid[0])
        directions=[(-1,0),(1,0),(0,-1),(0,1)]
        mv=0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    ar=1
                    queue=deque([(i,j)])
                    grid[i][j] = 0
                    while queue:
                        cr,cc=queue.popleft()
                        for dr,dc in directions:
                            nr=cr+dr
                            nc=cc+dc
                            if (0<=nr<m and 0<=nc<n and grid[nr][nc]==1):
                                ar=ar+1
                                queue.append((nr,nc))
                                grid[nr][nc] = 0
                    mv=max(mv,ar)
        return mv
                        

        
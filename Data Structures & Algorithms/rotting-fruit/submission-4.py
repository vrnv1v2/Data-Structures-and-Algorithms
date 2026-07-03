class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return
        m=len(grid)
        n=len(grid[0])
        directions=[(-1,0),(1,0),(0,-1),(0,1)]
        queue=deque()
        count=0
        fresh=0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    fresh+=1
                if grid[i][j]==2:
                    queue.append((i,j))
        while fresh>0 and queue:
            length=len(queue)
            for i in range(length):
                cr,cc=queue.popleft()
                for dr,dc in directions:
                    nr=cr+dr
                    nc=cc+dc
                    if (0<=nr<m and 0<=nc<n and grid[nr][nc]==1):
                        queue.append((nr,nc))
                        grid[nr][nc]=2
                        fresh-=1
            count+=1
        return count if fresh==0 else -1





        
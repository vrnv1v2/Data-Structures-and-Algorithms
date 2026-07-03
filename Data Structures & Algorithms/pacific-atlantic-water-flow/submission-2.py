class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        if not grid or not grid[0]:
            return []
        m=len(grid)
        n=len(grid[0])
        pac=set()
        atl=set()
        directions=[(-1,0),(1,0),(0,-1),(0,1)]
        res=[]
        queue1=deque()
        queue2=deque()
        for j in range(n):
            queue1.append((0,j))
            pac.add((0,j))
            queue2.append((m-1,j))
            atl.add((m-1,j))
        for i in range(m):
            queue1.append((i,0))
            pac.add((i,0))      
            queue2.append((i,n-1))
            atl.add((i,n-1))
        while queue1:
            cr,cc=queue1.popleft()
            for dr,dc in directions:
                nr=cr+dr
                nc=cc+dc
                if (0<=nr<m and 0<=nc<n and (nr,nc) not in pac and grid[nr][nc]>=grid[cr][cc]):
                    pac.add((nr,nc))
                    queue1.append((nr,nc))
        while queue2:
            cr,cc=queue2.popleft()
            for dr,dc in directions:
                nr=cr+dr
                nc=cc+dc
                if (0<=nr<m and 0<=nc<n and (nr,nc) not in atl and grid[nr][nc]>=grid[cr][cc]):
                    atl.add((nr,nc))
                    queue2.append((nr,nc))
        for i in pac:
            if i in atl:
               res.append(list(i))
        return res


        
        
        
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        rows=len(grid)
        cols=len(grid[0])
        count=0
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count+=1
                    queue = deque([(r, c)])
                    grid[r][c] = "0"
                    while queue:
                        cr, cc= queue.popleft()
                        for dr, dc in directions:
                            nr= cr + dr
                            nc = cc + dc
                            if (0<=nr<rows and 0<=nc<cols and grid[nr][nc]=="1"):
                                queue.append((nr,nc))
                                grid[nr][nc]="0"
        return count


        
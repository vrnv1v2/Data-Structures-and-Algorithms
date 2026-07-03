class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return board
        m=len(board)
        n=len(board[0])
        queue=deque()
        visited=set()
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        for i in range(m):
            for j in range(n):
                if (i == 0 or i == m - 1 or j == 0 or j == n - 1) and board[i][j] == 'O':
                    queue.append((i, j))
                    visited.add((i, j))
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        while queue:
            cr, cc = queue.popleft()
            for dr, dc in directions:
                nr, nc = cr + dr, cc + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'O' and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc))
                    
        # 3. Flip the trapped ones!
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O' and (i, j) not in visited:
                    board[i][j] = 'X'

        
        
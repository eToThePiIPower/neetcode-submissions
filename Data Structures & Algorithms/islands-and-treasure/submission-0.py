from collections import deque
INF = 2147483647

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])

        q = deque()
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 0: 
                    q.append((row, col))

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        while q:
            x, y = q.popleft()
            for dx, dy in directions:
                x2, y2 = x + dx, y + dy
                if 0 <= x2 < ROWS and 0 <= y2 < COLS and grid[x2][y2] == INF:
                    grid[x2][y2] = grid[x][y] + 1
                    q.append((x2, y2))

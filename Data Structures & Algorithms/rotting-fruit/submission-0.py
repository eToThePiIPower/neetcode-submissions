from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 2: q.append((row, col, 0))
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]
        max_level = 0

        while q:
            x, y, lvl = q.popleft()
            for dx, dy in dirs:
                nx = x + dx
                ny = y + dy
                if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == 1:
                    max_level = max(max_level, lvl + 1)
                    grid[nx][ny] = 2
                    q.append((nx, ny, lvl + 1))
        
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1: return -1
        return max_level

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        area = maxArea = 0
        def dfs(x: int, y: int) -> None:
            nonlocal area, maxArea
            if x < 0 or y < 0: return
            if x >= len(grid) or y >= len(grid[0]): return
            if grid[x][y] == 0: return

            area += 1
            maxArea = max(area, maxArea)
            grid[x][y] = 0

            dfs(x+1, y)
            dfs(x-1, y)
            dfs(x, y+1)
            dfs(x, y-1)
        
        for x in range(len(grid)):
            for y in range(len(grid[0])):
                area = 0
                dfs(x, y)
        
        return maxArea
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0

        def dfs(x, y):
            if grid[x][y] != "1":
                return

            grid[x][y] = "-1"
            
            if x > 0:
                dfs(x - 1, y)
            if x < len(grid) - 1:
                dfs(x + 1, y)
            if y > 0:
                dfs(x, y - 1)
            if y < len(grid[0]) - 1:
                dfs(x , y + 1)

        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == "1":
                    res += 1
                    dfs(x, y)

        return res
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        if not grid:
            return 0
        max_area=0
        rows=len(grid)
        columns=len(grid[0])
        def DFS(r,c):
            if r<0 or c<0 or r>=rows or c>=columns or grid[r][c]==0:
                return 0
            grid[r][c]=0
            area=1
            area+=DFS(r-1,c)
            area+=DFS(r+1,c)
            area+=DFS(r,c-1)
            area+=DFS(r,c+1)
            return area
        for r in range(rows):
            for c in range(columns):
                if grid[r][c]==1:
                    max_area=max(DFS(r,c),max_area)
        return max_area
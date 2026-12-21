class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        origin=image[sr][sc]
        if origin==color:
            return image
        rows,colums=len(image),len(image[0])
        def DFS(r,c):
            if r<0 or c<0 or r>=rows or c>=colums:
                return
            if image[r][c]!=origin:
                return
            image[r][c]=color
            DFS(r+1,c)
            DFS(r-1,c)
            DFS(r,c-1)
            DFS(r,c+1)
        DFS(sr,sc)
        return image
class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        if color == image[sr][sc]:
            return image
        
        saved_color = image[sr][sc]

        def fill(r,c):
            if r == -1 or c == -1:
                return 
            
            if r == len(image):
                return

            if c == len(image[0]):
                return 
            
            if image[r][c] != saved_color:
                return

            image[r][c] = color
            
            fill(r-1, c)
            fill(r, c-1)
            fill(r+1, c)
            fill(r, c+1)

        fill(sr, sc)

        return image
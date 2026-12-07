# Runtime: 2 ms
# Memory: 20 MB

class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        m=len(image)
        n=len(image[0])
        old_value=image[sr][sc]
        if old_value==color:
            return image
        def f(i,j):
            if i<0 or j<0 or i>=m or j>=n:
                return 
            if  image[i][j]!=old_value:
                return
         
            image[i][j]=color

            f(i+1,j)
            f(i-1,j)
            f(i,j+1)
            f(i,j-1)
            
        f(sr,sc)
        return image
            


        
class Solution:
    def isPathCrossing(self, path: str) -> bool:
    
        visited = set()
        visited.add((0,0))
        x = 0
        y = 0 
        for i in path:
            if i == "N":
                y +=1
            elif i == "S":
                y -= 1
            elif i == "E":
                x += 1
            else:
                x -= 1

            if (x,y) not in visited:
                visited.add((x,y))
            else:
                return True

        return False

        
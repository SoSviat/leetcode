class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:

        n = len(isConnected)
        seen = set()
        city_counter = 0

        def checkRoad(v):
            if v in seen:
                return                  
            for j in range(len(isConnected[v])):
                print('j - ',isConnected[v][j])
                if isConnected[v][j] == 1:
                    seen.add(v)
                    checkRoad(j)
                    
        for i in range(len(isConnected)):
            if i not in seen:
                city_counter += 1
                checkRoad(i)

#        print(city_counter)
        return city_counter
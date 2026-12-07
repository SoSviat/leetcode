from collections import defaultdict

class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:

        if source == destination:
            return True
            
        seen = set()

        graph = defaultdict(list)
        for a, b in edges:
            if a not in graph:
                graph[a] = []
            graph[a].append(b) 
            if b not in graph:
                graph[b] = []
            graph[b].append(a) 

        def checkPath(v):
            if v == destination:
                return True
            
            if v not in seen:
                seen.add(v)
            else:
                return False 

            for nei in graph[v]:
                if checkPath(nei):
                    return True

            return False
        return checkPath(source)

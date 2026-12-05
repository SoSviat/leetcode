class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:

        seen = []

        def checkroom(room):

            if room in seen:
                return
            
            seen.append(room)

            for i in range(len(rooms[room])):
                checkroom(rooms[room][i])

        
        checkroom(0)

        if len(seen) == len(rooms):
            return True

        return False

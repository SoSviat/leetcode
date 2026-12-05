class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:

        seen = set()

        def checkroom(room):

            if room in seen:
                return
            
            seen.add(room)

            for i in range(len(rooms[room])):
                checkroom(rooms[room][i])

        
        checkroom(0)

        if len(seen) == len(rooms):
            return True

        return False

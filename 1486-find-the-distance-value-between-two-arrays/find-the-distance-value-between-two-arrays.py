class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:

        sorted_arr2 = sorted(arr2)
        far_counter = 0

        def search_distance(goal):
            left = 0 
            right = len(arr2)-1

            while left <= right:
                mid = (left+right)//2

                if goal-d > sorted_arr2[mid]:
                    left = mid+1
                else:
                    right = mid-1
                
            if left >= len(sorted_arr2):
                return 1

            if sorted_arr2[left] > goal+d:
                return 1

            return 0

        for i in range(len(arr1)):
            far_counter += search_distance(arr1[i])


        return far_counter
        

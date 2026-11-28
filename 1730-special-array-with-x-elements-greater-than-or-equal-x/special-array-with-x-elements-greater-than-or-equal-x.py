class Solution:
    def specialArray(self, nums: list[int]) -> int:
    
        sorted_nums = sorted(nums)


        for i in range(len(nums)+1):
            
            l = 0
            r = len(sorted_nums)-1

            while l <= r:
                mid = (l+r)//2
                 
                if i <= sorted_nums[mid]:
                    r = mid-1
                else:
                    l = mid+1
            
            all_elem_more = len(sorted_nums)-l
            if i == all_elem_more:
                return i

        return -1

        #O(n log n)
        #O(n)
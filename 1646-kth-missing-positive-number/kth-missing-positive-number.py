class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        l = 0
        r = len(arr)-1

        while l <= r:
            mid = (l+r)//2

            missed_elem = arr[mid] - 1 - mid

            if missed_elem >= k:
                r = mid - 1
            else:
                l = mid + 1
        
        return k+l


#         dict_ = []

#         j = 0
#         i = 1  
#         while len(dict_) <= k:
#             if  j >= len(arr) or i < arr[j]:
#                 dict_.append(i)
#                 if len(dict_) == k:
#                     return i
#             else:
#                 j +=1

#             i += 1


#         if len(dict_) < k:
#             diff = k - len(dict_)
#             if dict_[-1] > arr[-1]:
#                 max_val = dict_[-1]
#             else:
#                 max_val = arr[-1]
                
#             return max_val + diff
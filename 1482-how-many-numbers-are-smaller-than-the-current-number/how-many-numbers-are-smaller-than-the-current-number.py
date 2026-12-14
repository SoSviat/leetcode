class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        
        cache = []
        res = []    

        for i in nums:
            cache.append(i)

        for i in nums:
            count = 0
            for j in cache:
                if i > j:
                    count += 1
        
            res.append(count)

        return(res)

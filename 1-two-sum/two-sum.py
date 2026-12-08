class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dict_= {}
  
        for i in range(len(nums)):
            searching_nub = target - nums[i]
            if searching_nub not in dict_:
                dict_[nums[i]] = i
            else:
                return (dict_[searching_nub], i)
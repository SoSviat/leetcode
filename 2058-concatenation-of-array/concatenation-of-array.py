class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        chache = []

        for i in nums:
            chache.append(i)

        for i in chache:
            nums.append(i)

        return nums


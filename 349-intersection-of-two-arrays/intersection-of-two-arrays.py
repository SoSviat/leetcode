class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        dict_ = {}
        res = []
        for i in nums1:
            dict_[i] = 1

        for i in nums2:
            if i in dict_:
                dict_[i] += 1

        for key, val in dict_.items():
            if val >= 2:
                res.append(key)

        return res
class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        dict_ = {}
        res = []
        for i in nums1:
            if i not in dict_:
                dict_[i] = 0
            dict_[i] += 1

        for i in nums2:
            if i in dict_ and dict_[i] > 0:
                res.append(i)
                dict_[i] -= 1
        #print(res)
        return res
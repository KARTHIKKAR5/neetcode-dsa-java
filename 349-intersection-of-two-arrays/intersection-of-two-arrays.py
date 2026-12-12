class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:

        nums1 = set(nums1)
        res = []
        for x in nums1:
            if x in nums2 and x not in res:
                res.append(x)
        return res






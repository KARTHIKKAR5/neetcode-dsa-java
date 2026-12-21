class Solution:
    def rob(self, nums: list[int]) -> int:
        p2=0
        p1=0
        for money in nums:
            curr=max(p1,p2+money)
            p2=p1
            p1=curr
        return p1
        
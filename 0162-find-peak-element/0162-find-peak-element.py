class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        a=nums.index(max(nums))
        return a
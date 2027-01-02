class Solution:
    def getCommon(self, nums1: list[int], nums2: list[int]) -> int:
        common= set(nums1) & set(nums2)
        return min(common) if common else -1
        
        
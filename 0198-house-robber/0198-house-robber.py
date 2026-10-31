class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums)==1:
            return nums[0]
        n=len(nums)
        best=[0]*n
        best[0]=nums[0]
        best[1]=max(nums[0],nums[1])
        for i in range(2,len(nums)):
            skip=best[i-1]
            rob=best[i-2]+nums[i]
            best[i]=max(skip,rob)
        return best[n-1] #the last element will hold the best of the list

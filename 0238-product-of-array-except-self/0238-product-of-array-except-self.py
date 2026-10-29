class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        #product of a number except self=left part product* right part product
        n=len(nums)
        running=1
        left=[1]*n # [1,1,1,1] if n = 4
        #left part product
        for i in range(n):
            left[i]=running
            running*=nums[i]
        
        #right part product
        right=[1]*n
        running=1
        for i in range(n-1,-1,-1):
            right[i]=running
            running*=nums[i]
        result=[1]*n
        for i in range(n):
            result[i]=left[i]*right[i]
        return result

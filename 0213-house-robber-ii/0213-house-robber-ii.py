class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def houserob(arr):
            if len(arr)==1:
                return arr[0]

            best=[0]*len(arr)
            best[0]=arr[0]
            best[1]=max(arr[0],arr[1])
            for i in range(2,len(arr)):
                skip=best[i-1]
                rob=best[i-2]+arr[i]
                best[i]=max(skip,rob)
            return best[len(arr)-1]
        if len(nums)==1:
            return nums[0]
        return max(houserob(nums[:-1]),houserob(nums[1:]))
    

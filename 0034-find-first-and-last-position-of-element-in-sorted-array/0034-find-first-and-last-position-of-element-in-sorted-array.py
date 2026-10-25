class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        first_position=-1
        left=0
        right=len(nums)-1

        #look for left
        while left<=right:
            mid=(left+right)//2
            if nums[mid]==target:
                first_position=mid
                right = mid-1
            elif target>nums[mid]:
                left=mid+1
            else:
                right = mid-1


        #look right
        left = 0
        right = len(nums) - 1
        last_position = -1
        while left<=right:
            mid=(left+right)//2
            if nums[mid]==target:
                last_position=mid
                left = mid+1
            elif target>nums[mid]:
                left=mid+1
            else:
                right = mid-1
                
        return[first_position,last_position]
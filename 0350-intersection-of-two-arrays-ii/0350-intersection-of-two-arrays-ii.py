class Solution(object):
    def intersect(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        result=[]
        count={}
        for num in nums1:
            count[num] = count.get(num,0)+1
           #1ststpe #count = [1:2,2:2]. [2,2]
            #2ndstpe[1:2,2:1] 
        
        for num in nums2:
            if count.get(num,0)>0:
                result.append(num)
                count[num]-=1

        return result
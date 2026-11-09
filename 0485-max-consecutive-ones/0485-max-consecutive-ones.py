class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        one=0
        best=0
        for num in nums:
            if num==1:
                one+=1
            else:
                one=0
            best = max(best,one)
        return best
    
           
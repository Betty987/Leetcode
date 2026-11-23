class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        result=[]
        for num in nums:
            result.append(num**2)
        return sorted(result)
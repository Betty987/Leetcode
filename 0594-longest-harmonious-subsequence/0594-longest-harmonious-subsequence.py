from collections import Counter
class Solution(object):
    def findLHS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = Counter(nums)
        longest = 0
        for num in count:
            if num+1 in count:
                current_length = count[num]+count[num+1]
                longest = max(longest,current_length)

        return longest

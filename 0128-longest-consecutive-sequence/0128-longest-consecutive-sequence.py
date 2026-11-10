class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        num_set=set(nums)
        best=0
        for num in num_set:
            if num-1 not in num_set: #it is the start of a sequence
                length=1
                #num=1....
                while num+length in num_set: #checks 1+1,1+2,1+3 is there
                    length+=1
                best=max(best,length)
        return best
class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        count_group=0
        running_sum=0
        seen={0:1}

        for num in nums:
            running_sum+=num
            count_group+=seen.get(running_sum-k,0)
            seen[running_sum]=seen.get(running_sum,0)+1
        return count_group
class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        # counts={}
        # for num in nums:
        #     counts[num]=counts.get(num,0)+1
        # for key,value in counts.items():
        #     if value>=2:
        #         return True
        # return False
        seen=set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False
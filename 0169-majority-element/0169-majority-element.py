class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count={}
        max=0
        for num in nums:
            #num:count[num]
            #2:1
            #3:2
            count[num]=count.get(num,0)+1
        for key,value in count.items():
            if value>max:
                max=value
                answer=key
        return answer

            

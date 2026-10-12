class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        common=[]
        setnum1=set()
        setnum2=set()
        for num in nums1:
            setnum1.add(num)
        for num in nums2:
            setnum2.add(num)
        common=[]

        #1,2.  #2
        #4,9,5. $9,4,8
        for num in setnum1:
            if num in setnum2:
                common.append(num)
    
        return common

       
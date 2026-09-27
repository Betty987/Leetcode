class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        res=[]
        anotb=[]
        bnota=[]
        set1=set(nums1)
        set2=set(nums2)
        for num in set1: #1,2,3,3
            if num not in set2:
                anotb.append(num)
        for num in set2:
            if num not in set1:
                bnota.append(num)
        res.append(anotb)
        res.append(bnota)
        return res
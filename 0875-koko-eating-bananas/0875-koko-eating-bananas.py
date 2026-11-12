class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        left,right=1,max(piles)
        while left<right:
            mid=(left+right)//2
            hours= sum((p + mid-1)//mid for p in piles)
            if hours<=h: # mid works but find a speed slower
                right=mid
            else:
                left=mid+1 #too slow
        return left
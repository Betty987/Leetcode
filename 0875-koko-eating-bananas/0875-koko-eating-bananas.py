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
            hours=0
            for p in piles:
                full_hours=p//mid  
                if (p%mid)!=0: 
                    full_hours+=1
                hours+=full_hours

            if hours<=h: # mid works but find a speed slower
                right=mid
            else:
                left=mid+1 #too slow
        return left
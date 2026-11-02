class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        left=0
        best=0
        count={}
        # the longest substring contaiining the same letter
        #we keep growing the window on the right and kick out from left when > k 
        for right in range(len(s)):
            count[s[right]]=count.get(s[right],0)+1
            while (right-left+1)- max(count.values()) > k: #changes needed=windowsize-count of the most frequent letter
                count[s[left]]-=1
                left+=1
            best=max(best,right-left+1)
        return best


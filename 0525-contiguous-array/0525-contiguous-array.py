class Solution(object):
    def findMaxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # keep a sum running through the array if we get a score again everything in between is balanced
        total=0
        best=0
        seen_scores={0:-1} # we keep track of the first time we saw these scores
        for i in range(len(nums)):
            if nums[i]==1:
                total+=1
            else:
                total-=1
            if total in seen_scores:
                best = max(best,i-seen_scores[total]) #the length between now and the first time we saw the score
            else:
                seen_scores[total]=i
        return best

    
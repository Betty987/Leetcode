class Solution(object):
    def nextGreatestLetter(self, letters, target):
        """
        :type letters: List[str]
        :type target: str
        :rtype: str
        """
        n=len(letters)
        left=0
        right=n-1
        ans=n
        while left<=right:
            mid=(left+right)//2
            if target<letters[mid]:
                ans=mid
                right=mid-1
            else:
                left=mid+1
        return letters[ans%n]
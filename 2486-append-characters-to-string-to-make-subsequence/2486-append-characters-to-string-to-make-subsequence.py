class Solution(object):
    def appendCharacters(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        j=0 #pointer at t
        for ch in s:
            if j<len(t) and ch==t[j]:
                j+=1
        return len(t)-j

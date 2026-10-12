class Solution(object):
    def findTheDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        counts={}
        for char in s:
            #get current count or 0 if it is new and add 1
            counts[char]=counts.get(char,0)+1
        for char in t:
            if counts.get(char,0)==0:
                return char
            counts[char]-=1
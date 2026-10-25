class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        #eg s="  hello world  "
        s=s.split() #["hello","world"]
        s=s[::-1] ##["world","hello"]
        s= " ".join(s)
        return s


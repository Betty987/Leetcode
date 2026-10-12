class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        total=0
        values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
        }
        for i in range(len(s)):
            if i+1<len(s) and values[s[i]]<values[s[i+1]]: #IV. 1 5 = 5-1=4
                total-=values[s[i]]
            else:       #VI 5 1 
                total+=values[s[i]]

        return total
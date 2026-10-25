class Solution(object):
    def judgeSquareSum(self, c):
        """
        :type c: int
        :rtype: bool
        """
        a=0
        b=int(c**0.5)
        while a<=b:
            if a*a + b*b == c:
                return True
            elif a*a + b*b > c:
                b-=1
            else:
                a+=1
        return False

class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """

        # if n<0:  #eg x^-n = (1/x)^5
        #     x=1/x
        #     n=-n #n becomes positive
        negative = n<0
        n=abs(n)
        def power(n):
            if n==0:
                return 1
            half=power(n//2)
            if n%2==0: #if the power is even.
                return half * half # 3^4 = 3^2 * 3^2
            else:#if the power is odd
                return half * half * x # 3^5 = 3^2 * 3^2 * 3
        result=power(n)
        if negative:
            return 1/result
        return result
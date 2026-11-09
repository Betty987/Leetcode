class Solution(object):
    def asteroidCollision(self, asteroids):
        """
        :type asteroids: List[int]
        :rtype: List[int]
        """
        stack=[]
        for num in asteroids:
            while num<0 and stack and stack[-1]>0: #about to collide
                if stack[-1]<-num:
                    stack.pop()
                elif stack[-1]==-num:
                    stack.pop()
                    num=0
                else:
                    num=0
            if num!=0:
                stack.append(num)
        return stack



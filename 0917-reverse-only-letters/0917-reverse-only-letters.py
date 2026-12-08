class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        #strings are immutable we can't directly change so turn it to a list of chars first
        chars=list(s)
        left=0
        right=len(chars)-1
        while left<right:
            if not chars[left].isalpha(): #skip if not letter
                left+=1
            elif not chars[right].isalpha():
                right-=1
            else: #both letters,swap
                chars[left],chars[right]=chars[right],chars[left]
             
                left+=1
                right-=1
            
        return "".join(chars)

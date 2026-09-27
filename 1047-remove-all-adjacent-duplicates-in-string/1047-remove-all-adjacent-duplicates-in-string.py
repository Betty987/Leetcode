class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[] #[char,count]
        for char in s:
            if stack and stack[-1][0]==char: #last element equal to char
                stack[-1][1]+=1 #increment the count
            else:
                stack.append([char,1]) #first time seeing it 
            if stack[-1][1]==2:
                stack.pop()
        return "".join(char*count for char,count in stack)
            
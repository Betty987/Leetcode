class Solution(object):
    def removeDuplicates(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        stack=[] #[[char1,count1],[char2,count2]...]
        for char in s:
            if stack and stack[-1][0]==char: #if the last element is char update its count
                stack[-1][1]+=1
            else:
                stack.append([char,1])
            if stack[-1][1]==k:# if the count of last element in the stack reachces k pop it
                stack.pop()
        return "".join(char * count for char,count in stack)

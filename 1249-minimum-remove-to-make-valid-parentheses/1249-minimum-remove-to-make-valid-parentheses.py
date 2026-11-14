class Solution(object):
    def minRemoveToMakeValid(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        remove=set()
        for i in range(len(s)):
            if s[i]=='(':
                stack.append(i)
            elif s[i]==')':
                if stack: #if stack not empty
                    stack.pop()
                else: #if empty this char need to be removed so mark its i
                    remove.add(i)
        remove.update(stack) #add leftover (( in the stack to be removed
        result=[]
        for i in range(len(s)):
            if i not in remove:
                result.append(s[i])
        return "".join(result)

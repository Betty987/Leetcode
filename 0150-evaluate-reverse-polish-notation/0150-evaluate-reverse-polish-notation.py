class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        stack=[]
        for token in tokens:
            if token in "+-*/": #if token is operator pop do operation and push
                top=stack.pop()
                bottom=stack.pop()
                if token == "+":
                    result=bottom+top
                elif token == "-":
                    result=bottom-top
                elif token == "*":
                    result=bottom*top
                elif token == "/":
                    result=int(float(bottom)/top)
                stack.append(result)
            else: #number
                stack.append(int(token))
        return stack[0]
                

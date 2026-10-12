class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        result=[]
        path=[]
        letters={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz",


        }
        def backtrack(index):
            if index==len(digits):
                result.append("".join(path))
                return
            digit=digits[index]
            for letter in letters[digit]:
                path.append(letter) #
                backtrack(index+1) #call the same function to get the letter from the second digit
                path.pop()
        backtrack(0)
        return result
class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        if not digits:
            return []

        digit_to_letters = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        result = []

        def backtrack(index, current):
            if index == len(digits):
                result.append(current)
                return

            letters = digit_to_letters[digits[index]]

            for letter in letters:
                backtrack(index + 1, current + letter)

        backtrack(0, "")
        return result


# def main():
#     digits = "23"
#     solution = Solution()
#     print("Question 3: Letter Combinations of a Phone Number")
#     print(f'Input: digits = "{digits}"')
#     print(f"Output: {solution.letterCombinations(digits)}")


# if __name__ == "__main__":
#     main()

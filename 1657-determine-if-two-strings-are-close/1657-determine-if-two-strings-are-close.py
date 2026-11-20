class Solution(object):
    def closeStrings(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: bool
        """
        count1={}
        count2={}
        # 1. count the letters in word1 and word2
        for ch in word1:
            count1[ch]=count1.get(ch,0)+1
        for ch in word2:
            count2[ch]=count2.get(ch,0)+1

# 2. same set of letters?  (hint: set(count1) gives the letters) # 3. same counts when sorted?  (hint: sorted(count1.values()))
        if set(count1)==set(count2) and sorted(count1.values())==sorted(count2.values()):
            return True
        return False


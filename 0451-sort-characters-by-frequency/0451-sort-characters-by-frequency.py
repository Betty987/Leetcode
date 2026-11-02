class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        count={}
        result=[]
        for char in s:
            count[char]=count.get(char,0)+1

        letters=sorted(count,key=lambda ch:count[ch],reverse=True) #sort by frequency put the biggest char first ["e","t","r"]

        for char in letters:
            result.append(char*count[char])
    
        return "".join(result)
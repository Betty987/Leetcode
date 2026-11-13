class Solution(object):
    def checkInclusion(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        #is s1 in s2
        if len(s1) > len(s2):
            return False
        need={}
        for ch in s1:
            need[ch]=need.get(ch,0)+1 #{a:1,b:1}
        left=0
        window={} #dict
        for right in range(len(s2)):
           window[s2[right]]=window.get(s2[right],0)+1
           while right-left+1 >len(s1): #break the rule window size > len
                window[s2[left]]-=1 #decrease the count in thte dictionary
                if window.get(s2[left])==0:
                    del window[s2[left]] #remove that letter
                left+=1
           if window==need:
                return True
        return False

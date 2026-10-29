from collections import defaultdict
class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        result=[]
        groups=defaultdict(list) #default dict
        for word in strs:
            #sorted(eat)->["a","e","t"]
            #"".join(sorted(eat))->"aet"
            label="".join(sorted(word)) 
            groups[label].append(word)
        for key,values in groups.items():
            result.append(values)
        return result

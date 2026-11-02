class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort(key=lambda x:x[0]) #given a list sort by the first element
        merged=[]
        for start,end in intervals:  #
            if not merged or start > merged[-1][1]: #if the merged list is empty or the start of the second is greater than the last element in the merged list
                merged.append([start,end]) # just append it as it is
            else: #we merge
                merged[-1][1]=max(merged[-1][1],end)
        return merged


class Solution(object):
    def minSetSize(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        count={}
        for num in arr:
            count[num]=count.get(num,0)+1  #{3:4,5:3,2:2,7:1}

        frequency=sorted(count.values(),reverse=True) #[4,3,2,1] sort by descending order

        removed=0
        chosen=0
        for c in frequency:
            removed+=c #remove 4 counts of 3
            chosen+=1 
            if removed>=0.5*len(arr): # if we have removed atleast half of the array
                return chosen
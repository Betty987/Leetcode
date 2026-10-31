import heapq
class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        count={}
        heap=[]
        result=[]

        for num in nums:
            count[num]=count.get(num,0)+1

        #num:frequency
        for num,freq in count.items():
            heapq.heappush(heap,(freq,num))
            if len(heap)>k:
                heapq.heappop(heap)
        for freq,num in heap:
            result.append(num)
        
        return result
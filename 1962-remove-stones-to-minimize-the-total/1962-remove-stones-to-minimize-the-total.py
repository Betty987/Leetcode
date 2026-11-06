import heapq
class Solution(object):
    def minStoneSum(self, piles, k):
        """
        :type piles: List[int]
        :type k: int
        :rtype: int
        """
        heap=[]
        #eg piles=[5,4,9]
        for pile in piles:
            #heap=[-9,-5,-4]
            heapq.heappush(heap,-pile)

        for _ in range(k):
            biggest=- heapq.heappop(heap) #9
            biggest=biggest-(biggest//2)
            heapq.heappush(heap,-biggest)
        return -sum(heap)

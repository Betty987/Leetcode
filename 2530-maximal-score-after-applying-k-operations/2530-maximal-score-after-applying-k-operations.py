import heapq
class Solution(object):
    def maxKelements(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        heap=[]
        score=0
        for num in nums:
            heapq.heappush(heap,-num) #[1,-10,-3,-3,-3]
        
        for _ in range(k):
            biggest=-heapq.heappop(heap)
            score+=biggest
            biggest=(biggest+2)//3
            heapq.heappush(heap,-biggest)
        return score

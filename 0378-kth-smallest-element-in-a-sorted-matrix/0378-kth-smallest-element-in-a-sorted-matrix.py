import heapq
class Solution(object):
    def kthSmallest(self, matrix, k):
        """
        :type matrix: List[List[int]]
        :type k: int
        :rtype: int
        """
        heap=[]
        rows=len(matrix)
        cols=len(matrix[0])

        for i in range(rows):
            for j in range(cols):
                heapq.heappush(heap,-matrix[i][j]) # we want to keep the smallest, a normal heap would pop the smallest so we put negative sign soo we pop the largest
                if len(heap)>k:
                    heapq.heappop(heap)
            
        return -heap[0] #if indexxing start from 0 the 
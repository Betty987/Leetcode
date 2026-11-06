import heapq
class Solution(object):
    def furthestBuilding(self, heights, bricks, ladders):
        """
        :type heights: List[int]
        :type bricks: int
        :type ladders: int
        :rtype: int
        """
        heap=[]
        for i in range(len(heights)-1):
            climb = heights[i+1]-heights[i]
            if climb<=0: #doesn't need a brick or ladder
                continue
            heapq.heappush(heap,climb)
            if len(heap)>ladders: #size of the heap=ladders u are using if > ladders u exhaust them
                bricks-=heapq.heappop(heap) #use bricks instead
            if bricks<0:
                return i # exhausted them,can't go any further ,return the index we are at
        return len(heights)-1 #we made to the end


from collections import defaultdict
class Solution(object):
    def networkDelayTime(self, times, n, k):
        """
        :type times: List[List[int]]
        :type n: int
        :type k: int
        :rtype: int
        """
        graph=defaultdict(list)
        for u,v,w in times:
            graph[u].append((v,w))

        distance={} # node:dist
        heap=[(0,k)] #dist,node
        while heap:
            dist,node=heapq.heappop(heap)
            if node in distance:
                continue
            distance[node]=dist #append node:dist in distance
            for nei,w in graph[node]:
                if nei not in distance:
                    heapq.heappush(heap,(dist+w,nei))
        if len(distance)<n:
            return -1
        return max(distance.values())
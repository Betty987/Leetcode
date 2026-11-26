from collections import deque
class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: bool
        """
        graph={i:[] for i in range(numCourses)}
        indegree=[0]*numCourses

        for a,b in prerequisites:
            #a depends on b
            #a's prerequesite goes up by 1
            graph[b].append(a)
            indegree[a]+=1
        queue=deque()
        for c in range(numCourses):
            if indegree[c]==0:
                queue.append(c)
        order=[]
        while queue:
            course=queue.popleft()
            order.append(course)
            for nxt in graph[course]: #0:1,2    
                indegree[nxt]-=1
                if indegree[nxt]==0:
                    queue.append(nxt)
                
        return len(order)==numCourses


from collections import deque
class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]
        """
        graph={i:[] for i in range(numCourses)}
        indegree=[0]*numCourses
        for a,b in prerequisites:
            #a needs b so its prerequisit goes up by 1
            graph[b].append(a) #who are waiting for me
            indegree[a]+=1

        queue=deque()
        order=[]
        for c in range(numCourses):
            if indegree[c]==0:
                queue.append(c)
        while queue:
            course=queue.popleft()
            order.append(course)
            for nxt in graph[course]:
                indegree[nxt]-=1
                if indegree[nxt]==0:
                    queue.append(nxt)
        return order if len(order)==numCourses else []


        

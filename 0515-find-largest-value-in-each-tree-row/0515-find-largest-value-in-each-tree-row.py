# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def largestValues(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        if not root:
            return []
        queue=deque([root]) #queue=1
        result=[]
        while queue:
            level=[] 
            for _ in range(len(queue)):
                node=queue.popleft() 
                level.append(node.val) #level=[1,]
                if node.left:
                    queue.append(node.left) #queue=[3,2]
                if node.right:
                    queue.append(node.right)
            result.append(max(level))
        return result

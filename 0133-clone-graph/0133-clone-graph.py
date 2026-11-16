"""
# Definition for a Node.
class Node(object):
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution(object):
    def cloneGraph(self, node):
        """
        :type node: Node
        :rtype: Node
        """
        if not node:
            return None
        copies={} #keeps copies of original nodes
        def clone(original): 
            if original in copies: #if original node in coppies dictionary
                return copies[original]
            copy=Node(original.val) #create a copy of the. original node
            copies[original]=copy
            for nei in original.neighbors:
                copy.neighbors.append(clone(nei))
            return copy
        return clone(node)

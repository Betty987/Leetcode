# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
def get_height(node):
        if not node:
            return 0
        left_height = get_height(node.left)
        right_height = get_height(node.right)
        return max(left_height,right_height)+1

class Solution(object):
#time=o(n2) space=O(h)
    def isBalanced(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        if not root:
            return True
        
        left_height=get_height(root.left)
        right_height=get_height(root.right)
        height_diff=abs(left_height-right_height)
        if height_diff>1:
            return False
        return self.isBalanced(root.left) and self.isBalanced(root.right)
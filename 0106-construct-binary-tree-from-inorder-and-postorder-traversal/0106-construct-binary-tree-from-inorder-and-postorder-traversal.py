# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def buildTree(self, inorder, postorder):
        """
        :type inorder: List[int]
        :type postorder: List[int]
        :rtype: Optional[TreeNode]
        """
        #postorder=left right root
        #inorder = left root right
        #inorder = [9,3,15,20,7], postorder = [9,15,7,20,3]
        if not postorder:
            return None
        root=TreeNode(postorder[-1])
        root_index = inorder.index(root.val)
        left_inorder=inorder[:root_index]
        left_size=len(left_inorder) #1
        left_postorder=postorder[:left_size]
        right_inorder=inorder[root_index+1:]
        right_postorder=postorder[left_size:len(postorder)-1]

        root.left=self.buildTree(left_inorder,left_postorder)
        root.right=self.buildTree(right_inorder,right_postorder)
        return root
        

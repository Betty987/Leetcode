# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def buildTree(self, preorder, inorder):
        """
        :type preorder: List[int]
        :type inorder: List[int]

        :rtype: Optional[TreeNode]

        """
        if not preorder:
            return None
        root = TreeNode(preorder[0])
        root_index=inorder.index(root.val)

        left_inorder=inorder[0:root_index]
        left_size=len(left_inorder)
        left_preorder=preorder[1:1+left_size]

        right_inorder=inorder[root_index+1:]
        right_preorder=preorder[1+left_size:]

        root.left=self.buildTree(left_preorder,left_inorder)
        root.right=self.buildTree(right_preorder,right_inorder)

        return root

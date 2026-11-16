class Solution(object):
    def goodNodes(self, root):
        def countGood(node, biggest):            # the helper, with the extra parameter
            if not node:
                return 0
            good = 1 if node.val >= biggest else 0
            biggest = max(biggest, node.val)
            left = countGood(node.left, biggest)
            right = countGood(node.right, biggest)
            return good + left + right

        return countGood(root, root.val)         # start it at the root
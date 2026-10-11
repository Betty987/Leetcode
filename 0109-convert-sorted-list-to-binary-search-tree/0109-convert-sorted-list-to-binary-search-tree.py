class Solution(object):
    def sortedListToBST(self, head):
        values = []
        current = head

        while current is not None:
            values.append(current.val)
            current = current.next

        def build(left, right):
            # Empty range: no node to create
            if left > right:
                return None

            mid = (left + right) // 2
            root = TreeNode(values[mid])

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(values) - 1)
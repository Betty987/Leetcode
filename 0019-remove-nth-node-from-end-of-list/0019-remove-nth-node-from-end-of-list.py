# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        # dummy node in front, so removing the head works the same way
        dummy = ListNode(0)
        dummy.next = head
        slow = dummy
        fast = dummy

        # give fast a head start of n+1 steps, so the gap between them is n
        for _ in range(n + 1):
            fast = fast.next

        # move both until fast falls off the end
        while fast:
            fast = fast.next
            slow = slow.next

        # slow is now right BEFORE the node to remove, so skip over it
        slow.next = slow.next.next
        return dummy.next
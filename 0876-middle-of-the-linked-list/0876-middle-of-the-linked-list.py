# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        # count=0
        # current=head
        # while current: #while it is not none
        #     count+=1
        #     current=current.next

        # #1-2-3-4-5 #count 5.  #5//2 = 2
        # #|
        # #curr
        # current=head
        # for i in range(count//2):
        #     current=current.next
        # return current
        slow,fast=head,head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        return slow
import heapq

class Solution(object):
    def mergeKLists(self, lists):
        heap = []

        # 1. Put the FIRST node of every list into the heap.
        #    (value, list_index, node). list_index breaks ties, because
        #    Python can't compare two ListNodes if the values are equal.
        for list_index, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, list_index, node))

        # 2. Dummy node trick: tail always points at the end of our answer.
        dummy = ListNode(0)
        tail = dummy

        # 3. Repeatedly take the smallest front node.
        while heap:
            value, list_index, smallest_node = heapq.heappop(heap)

            tail.next = smallest_node      # attach it to the answer
            tail = tail.next               # move tail forward

            # 4. That list's next node is now its new front, so push it in.
            if smallest_node.next:
                heapq.heappush(heap, (smallest_node.next.val, list_index, smallest_node.next))

        return dummy.next
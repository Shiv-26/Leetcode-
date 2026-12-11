import heapq


class Solution:
    def mergeKLists(self, lists):
        min_heap = []
        tie_breaker = 0

        for head in lists:
            if head is not None:
                heapq.heappush(min_heap, (head.val, tie_breaker, head))
                tie_breaker += 1

        dummy = ListNode(0)
        curr = dummy

        while min_heap:
            _, _, node = heapq.heappop(min_heap)
            curr.next = node
            curr = curr.next

            if node.next is not None:
                heapq.heappush(min_heap, (node.next.val, tie_breaker, node.next))
                tie_breaker += 1

        return dummy.next
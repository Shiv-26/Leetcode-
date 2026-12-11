# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution(object):

  def reverseKGroup(self, head, k):
    """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
    if not head or k <= 1:
      return head

    dummy = ListNode(0, head)
    group_prev = dummy

    while True:
      # 1. Check if there are at least k nodes left
      kth = group_prev
      for _ in range(k):
        kth = kth.next
        if not kth:
          return dummy.next

      group_next = kth.next

      # 2. Reverse the k nodes in place
      prev = group_next
      curr = group_prev.next
      while curr != group_next:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

      # 3. Connect previous group to new head, and advance group_prev
      new_group_tail = group_prev.next
      group_prev.next = kth
      group_prev = new_group_tail
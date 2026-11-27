# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        # now you have the midpoint(slow)
        curr = slow.next
        slow.next = None
        prev = None

        while curr is not None:
            next_temp = curr.next  # 1. store next node
            curr.next = prev  # 2. reverse pointer
            prev = curr  # 3. move prev forward
            curr = next_temp  # 4. move curr forward

        first, second = head, prev

        while second:
            nxt1 = first.next
            nxt2 = second.next

            first.next = second
            second.next = nxt1

            first = nxt1
            second = nxt2

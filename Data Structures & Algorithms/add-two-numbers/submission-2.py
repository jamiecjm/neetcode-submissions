# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        res = l1
        prev = l1
        extra = 0
        while l1 and l2:
            add = l1.val + l2.val + extra
            l1.val = int(str(add)[-1])

            if add >= 10:
                extra = 1
            else:
                extra = 0

            prev = l1
            l1 = l1.next
            l2 = l2.next

        tail = l1 or l2
        prev.next = tail
        while tail:
            add = tail.val + extra
            tail.val = int(str(add)[-1])

            if add >= 10:
                extra = 1
            else:
                extra = 0

            prev = tail
            tail = tail.next

        if extra:
            prev.next = ListNode(extra)

        return res
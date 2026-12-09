# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head
        currentNode = head

        while fast:
            if not fast.next or not fast.next.next:
                nextNode = slow.next
                slow.next = None
                currentNode = nextNode
                break

            if fast.next:
                slow = slow.next
                fast = fast.next.next

        previousNode = None
        while currentNode:
            nextNode = currentNode.next
            currentNode.next = previousNode
            previousNode = currentNode
            currentNode = nextNode

        a = head
        b = previousNode

        while a and b:
            c = a.next
            d = b.next
            a.next = b
            b.next = c
            a = c
            b = d

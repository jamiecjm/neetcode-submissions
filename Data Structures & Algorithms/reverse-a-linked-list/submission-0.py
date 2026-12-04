# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head

        prevNode = head 
        node = head.next
        head.next = None

        while node is not None:
            nextNode = node.next
            node.next = prevNode
            prevNode = node
            node = nextNode

        return prevNode

        
"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        indices = {}
        copy = []

        node = head
        i = 0
        while node:
            newNode = Node(node.val, node.next, node.random)
            copy.append(newNode)
            indices[node] = i
            node = node.next

            i += 1

        for c in copy:
            if c.next:
                nextIndex = indices[c.next]
                c.next = copy[nextIndex]

            if c.random:
                randomIndex = indices[c.random]
                c.random = copy[randomIndex]

        if len(copy) > 0:
            return copy[0]
        else:
            return None
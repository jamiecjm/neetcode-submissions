class Node:
    def __init__(self, val: int, next: Optional["Node"] = None) -> None:
        self.val = val
        self.next = next

class LinkedList:
    
    def __init__(self):
        self.dummy = Node(0)
        self.tail = None
    
    def get(self, index: int) -> int:
        node = self.dummy

        for _ in range(index + 1):
            node = node.next
            if node is None:
                return -1

        return node.val

    def insertHead(self, val: int) -> None:
        node = Node(val, self.dummy.next)
        self.dummy.next = node
        if self.tail is None:
            self.tail = node
        

    def insertTail(self, val: int) -> None:
        if self.tail is None:
            self.insertHead(val)
        else:
            self.tail.next = Node(val)
            self.tail = self.tail.next

    def remove(self, index: int) -> bool:
        node = self.dummy

        for _ in range(index):
            node = node.next
            if node is None:
                return False

        if not node.next:
            return False
        if node.next == self.tail:
            self.tail = node
            node.next = None
        else:
            node.next = node.next.next

        return True

    def getValues(self) -> List[int]:
        res = []

        node = self.dummy.next

        while node:
            res.append(node.val)
            node = node.next

        return res

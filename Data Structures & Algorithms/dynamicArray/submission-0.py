class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.list = [0] * capacity
        self.length = 0

    def get(self, i: int) -> int:
        return self.list[i]

    def set(self, i: int, n: int) -> None:
        self.list[i] = n

    def pushback(self, n: int) -> None:
        if self.length == self.capacity:
            self.resize()

        self.list[self.length] = n
        self.length += 1

    def popback(self) -> int:
        self.length -= 1
        return self.list[self.length]

    def resize(self) -> None:
        self.capacity *= 2

        self.list = self.list[:self.length] + [0] * (self.capacity - self.length)

    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity
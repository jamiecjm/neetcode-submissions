class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []

        for i, p in enumerate(position):
            cars.append((p, (target - p)/speed[i]))

        cars.sort(reverse=True)

        stack = []

        for p, h in cars:
            stack.append(h)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)
            

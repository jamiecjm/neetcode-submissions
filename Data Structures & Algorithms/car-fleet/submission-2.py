class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []

        for i, p in enumerate(position):
            cars.append((p, (target - p)/speed[i]))

        cars.sort()

        res = 1
        while len(cars) >= 2:
            # print(cars)            
            c1, c2 = cars.pop(), cars.pop()

            if c2[1] <= c1[1]:
                cars.append(c1)
            else:
                res += 1
                cars.append(c2)

        return res
            

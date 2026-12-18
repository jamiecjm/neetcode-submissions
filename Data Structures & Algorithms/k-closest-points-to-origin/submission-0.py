class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = [(math.sqrt(x ** 2 + y ** 2), x, y) for x, y in points]

        heapq.heapify(dist)

        res = []

        for _ in range(k):
            _, x, y = heapq.heappop(dist)
            res.append([x, y])

        return res
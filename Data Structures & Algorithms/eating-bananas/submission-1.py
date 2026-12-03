class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = piles[-1]

        while l <= r:
            m = (l + r)//2

            totalH = 0
            for p in piles:
                totalH += math.ceil(p/m)

            if totalH <= h:
                res = m
                r = m - 1
            else:
                l = m + 1

        return res
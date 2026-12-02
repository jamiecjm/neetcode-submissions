class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0

        topCharCount = 0
        count = defaultdict(int)
        longestS = 0

        while r < len(s):
            count[s[r]] += 1
            topCharCount = max(topCharCount, count[s[r]])

            while r - l + 1 > topCharCount + k:
                count[s[l]] -= 1
                l += 1

            longestS = max(longestS, r - l + 1)

            r += 1

        return longestS
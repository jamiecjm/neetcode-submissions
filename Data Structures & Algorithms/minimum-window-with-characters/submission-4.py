class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        res = ""

        shortest = len(s)
        count = defaultdict(int)
        totalCount = 0

        for c in t:
            count[c] += 1
            totalCount += 1

        l, r = 0, 0
        while l < len(s) and r < len(s):
            if s[l] not in count:
                l += 1
                r += 1
                continue
            if s[r] not in count:
                r += 1
                continue

            count[s[r]] -= 1
            if count[s[r]] >= 0:
                totalCount -= 1
            
            while totalCount == 0:
                length = r - l + 1
                if length <= shortest:
                    shortest = length
                    res = s[l:r+1]
                if s[l] in count:
                    count[s[l]] += 1
                    if count[s[l]] > 0:
                        totalCount += 1
                l += 1
            while l < len(s) and s[l] not in count:
                l += 1
            r += 1
                

        return res
        
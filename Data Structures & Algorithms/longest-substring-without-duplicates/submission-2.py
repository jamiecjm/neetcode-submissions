class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        res = 0
        charSet = set()

        while r < len(s):
            if s[r] not in charSet:
                charSet.add(s[r])
                res = max(res, r - l + 1)
            else:
                while s[l] != s[r]:
                    charSet.remove(s[l])
                    l += 1
                l += 1
            r += 1

        return res

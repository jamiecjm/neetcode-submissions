class Solution:
    def isPalindrome(self, s: str) -> bool:
        sanitised = ''

        for c in s:
            if c.isalnum():
                sanitised += c

        i = 0
        j = len(sanitised) - 1

        while i <= j:
            if sanitised[i].lower() != sanitised[j].lower():
                return False
            i += 1
            j -= 1

        return True
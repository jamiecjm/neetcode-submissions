class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        match = {
            '(': ')',
            '{': '}',
            '[': ']',
        }
        charSet = set(['(', '{', '['])
        for char in s:
            if char in charSet:
                stack.append(char)
            else:
                if len(stack) == 0:
                    return False
                    
                a = stack.pop()
                if match[a] != char:
                    return False

        return len(stack) == 0
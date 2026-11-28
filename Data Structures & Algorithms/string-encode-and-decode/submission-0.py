class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for word in strs:
            encoded += f'{len(word)}'
            encoded += '#'
            encoded += word

        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        length = ''

        while i < len(s):
            while s[i] != '#':
                length += s[i]
                i += 1
            i += 1
            decoded.append(s[i:i + int(length)])
            i += int(length)
            length = ''
            

        return decoded

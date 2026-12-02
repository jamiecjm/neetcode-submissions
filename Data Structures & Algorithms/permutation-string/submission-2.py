class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        count1 = defaultdict(int)
        totalCount = 0
        for char in s1:
            count1[char] += 1
            totalCount += 1
        
        l = 0

        for r, char2 in enumerate(s2):
            while count1.get(char2, 0) == 0 and l < r:
                count1[s2[l]] += 1
                totalCount += 1
                l += 1

            if count1.get(char2, 0) != 0:
                count1[char2] -= 1
                totalCount -= 1

                if totalCount == 0:
                    return True
            else:
                l += 1
                
            
        return False
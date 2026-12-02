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
            print(f'l {l}')
            print(f'r {r}')
            while count1.get(char2, 0) == 0 and l < r:
                count1[s2[l]] += 1
                totalCount += 1
                l += 1
                print(f'count1[s2[l]] {count1[s2[l]]}')
                print(f'totalCount {totalCount}')
                print(f'l {l}')

            if count1.get(char2, 0) != 0:
                count1[char2] -= 1
                totalCount -= 1
                print(f'count1[char2] {count1[char2]}')
                print(f'totalCount {totalCount}')

                if totalCount == 0:
                    return True
            else:
                l += 1
                
            
        return False
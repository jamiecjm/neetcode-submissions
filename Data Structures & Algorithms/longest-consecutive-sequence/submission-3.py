class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        longest = 0
        numSet = set(nums)
        seen = set()

        for n in nums:
            if n in seen:
                continue
            seen.add(n)
            count = 1
            prevN = n - 1

            while prevN in numSet:
                count += 1
                seen.add(prevN)
                prevN -= 1
            nextN = n + 1

            while nextN in numSet:
                count += 1
                seen.add(nextN)
                nextN += 1
                
            if count > longest:
                longest = count

        return longest

        
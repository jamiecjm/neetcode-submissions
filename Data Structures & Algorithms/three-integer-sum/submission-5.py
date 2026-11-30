class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() #O(nlogn)
        res = []
        for i in range(0, len(nums)-2):
            n = nums[i]
            if i > 0 and n == nums[i-1]:
                continue
            
            if n > 0:
                break

            l = i + 1
            r = len(nums) - 1
            target = 0 - n

            while l < r:
                if nums[l] + nums[r] < target:
                    l += 1
                elif nums[l] + nums[r] > target:
                    r -= 1
                else:
                    res.append([n, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
                    while nums[r] == nums[r+1] and l < r:
                        r -= 1

        return res
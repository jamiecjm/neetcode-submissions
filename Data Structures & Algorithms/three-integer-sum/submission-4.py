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

            twoSum = self.twoSum(nums[i+1:], 0 - n)

            for j in twoSum:
                res.append([n] + list(j))

        return res

        
    def twoSum(self, nums: List[int], target) -> list:
        res = []

        l = 0
        r = len(nums) - 1

        while l < r:
            if nums[l] + nums[r] < target:
                l += 1
            elif nums[l] + nums[r] > target:
                r -= 1
            else:
                res.append([nums[l], nums[r]])
                l += 1
                r -= 1
                while nums[l] == nums[l-1] and l < r:
                    l += 1
                while nums[r] == nums[r+1] and l < r:
                    r -= 1

        return res
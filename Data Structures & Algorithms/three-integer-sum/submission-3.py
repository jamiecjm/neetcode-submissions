class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sortedNums = sorted(nums) #O(nlogn)
        twoSumTarget = []

        for n in sortedNums:
            twoSumTarget.append(0 - n)


        threeSumSet = set()
        for i in range(0, len(sortedNums)-2):
            twoSumSet = self.twoSum(sortedNums[i+1:], twoSumTarget[i])
            # print(twoSumSet)

            for j in twoSumSet:
                threeSumSet.add(tuple([sortedNums[i]] + list(j)))

        res = []
        for s in threeSumSet:
            res.append(list(s))

        return res

        
    def twoSum(self, nums: List[int], target) -> set:
        twoSumSet = set()

        l = 0
        r = len(nums) - 1
        # print(f'target {target}')
        # print(f'nums {nums}')

        while l < r:
            # print(f'l {l}')
            # print(f'r {r}')
            # print(f'sum {nums[l] + nums[r]}')
            if nums[l] + nums[r] < target:
                l += 1
            elif nums[l] + nums[r] > target:
                r -= 1
            else:
                twoSumSet.add((nums[l], nums[r]))
                l += 1

        return twoSumSet
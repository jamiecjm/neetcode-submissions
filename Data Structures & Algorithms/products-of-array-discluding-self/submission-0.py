class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        for i in range(len(nums)-1,-1,-1):
            if i == len(nums)-1:
                suffix[i] = 1
            else:
                suffix[i] = nums[i+1] * suffix[i+1]


        res = []
        for i in range(len(nums)):
            if i == 0:
                prefix[i] = 1
            else:
                prefix[i] = nums[i-1] * prefix[i-1]

            if i == 0:
                res.append(suffix[i])
            elif i == len(nums) - 1:
                res.append(prefix[i])
            else:
                res.append(prefix[i] * suffix[i])

        return res
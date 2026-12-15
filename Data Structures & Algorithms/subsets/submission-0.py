class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return [[]]

        n = nums[0]
        res = [[n]]

        subset = self.subsets(nums[1:])
        res += subset
        for s in subset:
            if s:
                res.append([n] + s)
  
        return res
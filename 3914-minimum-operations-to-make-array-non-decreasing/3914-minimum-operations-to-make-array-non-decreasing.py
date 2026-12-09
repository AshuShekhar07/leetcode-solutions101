class Solution:
    def minOperations(self, nums: list[int]) -> int:

        x = 0

        for i in range(1,len(nums)):
            if nums[i]< nums[i - 1]:
                x += nums[i - 1] - nums[i]

        return x
        
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Check every possible combination of two numbers
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
                    
        return []
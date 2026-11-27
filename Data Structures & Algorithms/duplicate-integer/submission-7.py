class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        # 1. Sort the array first so duplicates are adjacent
        nums.sort()
        
        # 2. Check if the current number is the same as the previous one
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                return True
                
        return False
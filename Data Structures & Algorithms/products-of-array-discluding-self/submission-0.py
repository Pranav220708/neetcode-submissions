class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # 1. Setup the final answer array with 1s
        res = [1] * len(nums)
        
        # 2. The Forward Pass (Prefix)
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
            
        # 3. The Backward Pass (Postfix)
        postfix = 1
        # Loop backwards: start at the last index, stop before -1, step by -1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
            
        return res
        
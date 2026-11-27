class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Dictionary to map: { number_value : index }
        prevMap = {} 
        
        for i, n in enumerate(nums):
            diff = target - n 
            
            # If the difference is in our map, we found the pair!
            if diff in prevMap:
                return [prevMap[diff], i]
                
            # Otherwise, add the current number to the map
            prevMap[n] = i
            
        return []
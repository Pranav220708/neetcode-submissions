class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
          count = {}
    # Create empty shelves. We need enough shelves for the length of nums + 1
          freq = [[] for i in range(len(nums) + 1)]
    
    # 1. Build the dictionary scoreboard
          for n in nums:
             count[n] = 1 + count.get(n, 0)
        
    # 2. Put the numbers on the correct shelves
          for n, c in count.items():
              freq[c].append(n)
        
          res = []
    # 3. Walk backwards from the end of the shelf to get the top K
          for i in range(len(freq) - 1, 0, -1):
              for n in freq[i]:
                  res.append(n)
                  if len(res) == k:
                       return res
                  
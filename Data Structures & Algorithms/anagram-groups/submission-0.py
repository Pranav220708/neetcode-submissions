class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # 1. Create a dictionary where every new key automatically starts with an empty list []
        anagram_map = collections.defaultdict(list)
        
        # 2. Loop through every word in the array
        for word in strs:
            # Create the blank scoreboard of 26 zeros
            count = [0] * 26 
            
            # 3. Count the letters in the current word
            for char in word:
                # ord() gets the math value of a letter. 
                # ord(char) - ord('a') maps 'a' to index 0, 'b' to 1, etc.
                count[ord(char) - ord('a')] += 1 
                
            # 4. Freeze the list into a tuple and use it as the dictionary key
            # Then append the original word to that key's list
            anagram_map[tuple(count)].append(word)
            
        # 5. Return just the grouped lists as a list of lists
        return list(anagram_map.values())
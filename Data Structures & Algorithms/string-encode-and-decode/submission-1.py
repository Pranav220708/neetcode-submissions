class Solution:

    
    
    def encode(self, strs: list[str]) -> str:
        """Encodes a list of strings to a single string."""
        encoded_string = ""
        for s in strs:
            # Append the length, the delimiter, and the string itself
            encoded_string += str(len(s)) + "#" + s
        return encoded_string

    def decode(self, s: str) -> list[str]:
        """Decodes a single string to a list of strings."""
        decoded_list = []
        i = 0
        
        while i < len(s):
            # 1. Find the delimiter to know where the number ends
            j = i
            while s[j] != "#":
                j += 1
                
            # 2. Extract the length integer
            length = int(s[i:j])
            
            # 3. Scoop up the exact word using the length
            word = s[j + 1 : j + 1 + length]
            decoded_list.append(word)
            
            # 4. Jump the pointer forward to the start of the next word
            i = j + 1 + length
            
        return decoded_list

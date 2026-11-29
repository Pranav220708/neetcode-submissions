class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # Handle empty input right away
        if not nums:
            return 0

        # Convert to a set for O(1) lookups and automatic duplicate removal
        num_set = set(nums)
        longest = 0

        for n in num_set:
            # Only start counting if `n` has no left neighbor in the sequence
            if (n - 1) not in num_set:
                current_num = n
                current_streak = 1

                # Extend the consecutive run forward as far as consecutive integers exist
                while (current_num + 1) in num_set:
                    current_num += 1
                    current_streak += 1

                # Track the maximum sequence length seen so far
                longest = max(longest, current_streak)

        return longest
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)

        longest = 0
        for n in seen:
            m = n - 1
            if m not in seen:
                seq = 1
                while n + seq in seen:
                    seq += 1
            
                longest = max(longest, seq)
        
        return longest
        
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        right = 0
        S = len(s)

        longest = 0
        while right < S:
            c = s[right]

            while c in seen:
                seen.remove(s[left])
                left += 1
            
            seen.add(c)
            longest = max(longest, right - left + 1)
            right += 1
        
        return longest
            

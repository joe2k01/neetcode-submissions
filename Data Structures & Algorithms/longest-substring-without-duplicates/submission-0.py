class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = defaultdict(int)
        left = 0
        right = 0
        S = len(s)

        longest = 0
        while right < S:
            c = s[right]
            seen[c] += 1

            while seen[c] > 1:
                seen[s[left]] -= 1
                left += 1
            
            longest = max(longest, right - left + 1)
            right += 1
        
        return longest
            

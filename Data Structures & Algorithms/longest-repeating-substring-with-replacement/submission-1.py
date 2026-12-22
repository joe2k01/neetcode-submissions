class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = defaultdict(int)
        S = len(s)

        left = 0
        right = 0

        highest = 0
        res = 0
        while right < S:
            counts[s[right]] += 1

            highest = max(highest, counts[s[right]])
            while (right - left + 1) - highest > k:
                counts[s[left]] -= 1
                left += 1
            
            res = max(res, right - left + 1)
            right += 1
        
        return res
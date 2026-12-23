class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        S1 = len(s1)
        S2 = len(s2)

        if S1 > S2:
            return False
        
        base = defaultdict(int)
        for c in s1:
            base[c] += 1
        
        left = 0
        comparison = defaultdict(int)
        for c in s2[:S1]:
            comparison[c] += 1
        
        for i in range(S1, S2):
            if base == comparison:
                return True

            j = i - S1
            left_char = s2[j]
            comparison[left_char] -= 1
            if comparison[left_char] == 0:
                del comparison[left_char]
            
            right_char = s2[i]
            comparison[right_char] += 1
        
        return base == comparison

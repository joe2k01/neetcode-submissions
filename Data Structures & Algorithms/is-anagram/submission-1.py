from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        mem = [0] * 26

        def to_idx(c: str):
            return ord(c) - ord('a')
        
        for c in s:
            mem[to_idx(c)] += 1
        
        for c in t:
            i = to_idx(c)
            mem[i] -= 1

            if mem[i] < 0:
                return False
        
        return sum(mem) == 0
        

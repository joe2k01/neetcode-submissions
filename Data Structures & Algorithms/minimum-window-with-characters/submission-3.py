class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""
    
        base = defaultdict(int)
        compare = defaultdict(int)
        
        for c in t:
            base[c] += 1
        
        have, need = 0, len(base)
        res, res_len = [-1, -1], float("infinity")
        l = 0

        for r in range(len(s)):
            c = s[r]
            compare[c] += 1

            if c in base and compare[c] == base[c]:
                have += 1

            while have == need:
                new_len = r - l + 1
                if new_len < res_len:
                    res = [l, r]
                    res_len = new_len
                
                cl = s[l]
                compare[cl] -= 1
                if cl in base and compare[cl] < base[cl]:
                    have -= 1
                l += 1
        
        l, r = res

        return s[l:r + 1] if res_len != float("infinity") else ""
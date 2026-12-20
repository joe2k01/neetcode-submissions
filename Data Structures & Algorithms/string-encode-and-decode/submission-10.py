marker = '!'

class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        
        for s in strs:
            res += str(len(s)) + marker + s
        
        return res

    def decode(self, s: str) -> List[str]:
        print(s)
        if not s:
            return []

        items = []

        left = 0
        right = 1
        S = len(s)

        while right < S:
            if s[right] != marker:
                right += 1
                continue

            length = int(s[left:right])

            start = right + 1
            end = start + length

            items.append(s[start:end])

            left = end
            right = left + 1
        
        return items


        
        
        
        
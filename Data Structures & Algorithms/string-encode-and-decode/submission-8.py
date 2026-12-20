sep = '\n\r'

class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ''
        
        whole = sep.join(strs)

        return sep + whole

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        
        return s.split(sep)[1:]
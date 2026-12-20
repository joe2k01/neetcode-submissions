prefix = "encoder"

class Solution:

    def encode(self, strs: List[str]) -> str:
        return '\n'.join([prefix, *strs]) if strs else ''

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        
        return s.split('\n')[1:]
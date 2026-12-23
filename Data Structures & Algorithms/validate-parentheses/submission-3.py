mapper = {
    ")": "(",
    "]": "[",
    "}": "{"
}

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for bracket in s:
            mapped = mapper.get(bracket)
            if not mapped:
                stack.append(bracket)
            elif stack and stack[-1] == mapped:
                stack.pop()
            else:
                return False
        
        return not stack
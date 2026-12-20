class Solution:
    def isPalindrome(self, s: str) -> bool:
        sanitised = "".join(c.lower() for c in s if c.isalnum())

        left = 0
        right = len(sanitised) - 1

        while left < right:
            l = sanitised[left]
            r = sanitised[right]

            if l != r:
                return False
            
            left += 1
            right -= 1
        
        return True
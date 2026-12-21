class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        N = len(numbers)
        left = 0
        right = N - 1

        def current():
            return numbers[left] + numbers[right]

        curr = current()
        while curr != target:
            if curr > target:
                right -= 1
            else:
                left += 1
            
            curr = current()
        
        return [left + 1, right + 1]
        

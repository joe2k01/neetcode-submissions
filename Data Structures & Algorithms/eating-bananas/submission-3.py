class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        upper_bound = max(piles)
        lower_bound = 1

        left = lower_bound
        right = upper_bound

        min_h = float("infinity")
        while left <= right:
            mid = left + (right - left) // 2

            consumes = sum(map(lambda x: math.ceil(x / mid), piles))

            if consumes > h:
                left = mid + 1
            elif consumes <= h:
                right = mid - 1
                min_h = min(mid, min_h)
        
        return min(min_h, upper_bound)
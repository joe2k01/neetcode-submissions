class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mins = [prices[0]]
        for p in prices[1:]:
            mins.append(min(p, mins[-1]))
        
        highest = 0
        for i, p in enumerate(prices[1:]):
            if p > mins[i]:
                highest = max(highest, p - mins[i])
        
        return highest
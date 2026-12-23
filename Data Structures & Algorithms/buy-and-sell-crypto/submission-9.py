class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        small = float("inf")
        maxProfit = 0

        for value in prices:
            if value < small:
                small = value
            if (value - small) > maxProfit:
                maxProfit = value - small
        
        return maxProfit
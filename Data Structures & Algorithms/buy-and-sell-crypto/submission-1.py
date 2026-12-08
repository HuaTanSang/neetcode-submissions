class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0] 
        max_profit = 0 

        for i, price in enumerate(prices): 
            min_price = min(min_price, price) 
            current_profit = (price - min_price) if (price - min_price) > 0 else 0
            max_profit = max(current_profit, max_profit)
        
        return max_profit
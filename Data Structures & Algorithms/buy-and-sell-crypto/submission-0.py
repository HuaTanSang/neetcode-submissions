class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Brute force
        max_profit = 0
        n = len(prices)

        for i in range(0, n, 1): 
            for j in range(i, n, 1): 
                if prices[j] < prices[i]: 
                    continue
                else:
                    max_profit = max(max_profit, prices[j] - prices[i])
        
        return max_profit
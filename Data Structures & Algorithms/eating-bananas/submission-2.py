class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n = len(piles) 
        m = max(piles) 

        # Brute Force
        for i in range(1, m + 1, 1): 
            sum_time = 0
            for num in piles: 
                sum_time += math.ceil(num / i)
                if sum_time > h: 
                    break
            
            if sum_time <= h: 
                return i

        return 0
            
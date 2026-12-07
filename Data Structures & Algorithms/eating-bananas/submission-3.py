class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 0
        right = max(piles) 

        k = right
        while left <= right: 
            # compute mid (k) 
            mid = (left + right) // 2

            # compute total time
            sum_time = 0
            for bananas in piles: 
                sum_time = math.ceil(bananas / mid)
            
            # Formulate condition
            if sum_time > h:
                left = mid + 1
            elif sum_time <= h:
                k = mid
                right = mid - 1
        return k
























            
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        maxAmt = 0 

        while left <= right: 
            print(left, right)
            currAmt = min(heights[left], heights[right]) * (right - left)
            
            if currAmt > maxAmt:
                maxAmt = currAmt

            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
        
        return maxAmt
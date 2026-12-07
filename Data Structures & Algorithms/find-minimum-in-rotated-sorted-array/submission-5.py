class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right: 
            mid = (left + right) // 2
            if left == right: 
                return nums[left]
            elif nums[left] > nums[right]: 
                left = mid
            else: 
                right = mid
        return -1

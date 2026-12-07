class Solution:
    def findMin(self, nums: List[int]) -> int:
        _min = nums[0] 
        for num in nums: 
            _min = min(_min, num)

        return _min
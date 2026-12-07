class Solution:
    def findMin(self, nums: List[int]) -> int: 
        left = 0
        right = len(nums) - 1

        while left < right: 
            mid = (left + right) // 2
            if nums[mid] > nums[right]: 
                left = mid + 1
            else: # nums[mid] > nums[right] 
                right = mid
    
        return left, nums[left]

    def binSearch(self, nums: List[int], left: int, right: int, target: int) -> int: 
        while left <= right: 
            mid = (left + right) // 2

            if nums[mid] == target: 
                return mid
            elif nums[mid] > target: 
                right = mid - 1
            else: 
                left = mid + 1
        
        return -1

    def search(self, nums: List[int], target: int) -> int:
        n = len(nums) - 1

        min_id, _min = self.findMin(nums)
        print(min_id), 
        print(_min)

        if nums[min_id] == target: 
            return min_id
        elif nums[0] <= target and target <= nums[min_id - 1]: 
            return self.binSearch(nums, 0, min_id - 1, target)
        else: 
            return self.binSearch(nums, min_id + 1, n, target)


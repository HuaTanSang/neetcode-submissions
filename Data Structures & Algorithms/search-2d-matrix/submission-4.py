class Solution:
    def binSearch(self, column: List[int], target) -> bool: 
        left = 0
        right = len(column) - 1

        while left <= right: 
            mid = (left + right) // 2
            if column[mid] == target: 
                return True
            elif column[mid] < target: 
                left = mid + 1
            else: 
                right = mid - 1

        return False

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        c_left = 0
        c_right = len(matrix[0]) - 1

        r_left = 0
        r_right = len(matrix) - 1

        while r_left <= r_right: 
            r_mid = (r_left + r_right) // 2
            
            if matrix[r_mid][c_left] <= target and target <= matrix[r_mid][c_right]: 
                return self.binSearch(matrix[r_mid], target) 
            elif matrix[r_mid][c_right] < target: 
                r_left = r_mid + 1
            else: 
                r_right = r_mid - 1
        
        return False
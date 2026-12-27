class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # find the first row where the starting value is greater than our target and use the row before that 
        # once we find this row, perform binary search to find the target value 
        if not matrix or not matrix[0]:
            return False  
    
        if matrix[0][0] > target:
            return False

        targetrow = 0
        for rowindex, row in enumerate(matrix):
            if row[0] <= target:
                targetrow = rowindex
            else:
                break
        
        left = 0
        right = len(matrix[0]) - 1
        nums = matrix[targetrow]

        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return True
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1

        return False 
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        
        top, bottom = 0, len(matrix) - 1
        target_row = -1

        while top <= bottom:
            mid = (top + bottom) // 2
            start = matrix[mid][0]
            end = matrix[mid][-1]

            if start <= target <= end:
                target_row = mid
                break
            elif target < start:
                bottom = mid - 1
            else:
                top = mid + 1
        
        if target_row == -1:
            return False
        
        row = matrix[target_row]
        left, right = 0, len(row) - 1

        while left <= right:
            mid = (left + right) // 2

            if target == row[mid]:
                return True
            elif target < row[mid]:
                right = mid - 1
            else:
                left = mid + 1
        return False
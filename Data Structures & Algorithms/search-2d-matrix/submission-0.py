from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:  # Handle empty matrix
            return False

        rows, cols = len(matrix), len(matrix[0])

        # Binary search to find the correct row
        low, high = 0, rows - 1
        while low <= high:
            mid = (low + high) // 2
            if target > matrix[mid][-1]:  
                low = mid + 1
            elif target < matrix[mid][0]:  
                high = mid - 1
            else:
                row = mid  # Target is within this row
                break
        else:
            return False  # If we exit without finding a row

        # Binary search within the row
        l, r = 0, cols - 1
        while l <= r:
            m = (l + r) // 2
            if target > matrix[row][m]:
                l = m + 1
            elif target < matrix[row][m]:
                r = m - 1
            else:
                return True  # Found the target

        return False  # Target not found in the row

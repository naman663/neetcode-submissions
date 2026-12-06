class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def bin_search_row(matrix_row: List[int], target: int) -> bool:
            left = 0
            right = len(matrix_row) - 1
            middle = (left + right) // 2

            while True:
                if left > right:
                    return False

                if matrix_row[middle] == target:
                    return True

                if matrix_row[middle] > target:
                    right = middle - 1

                if matrix_row[middle] < target:
                    left = middle + 1
                
                middle = (left + right) // 2
        
        left_row = 0
        right_row = len(matrix) - 1
        middle_row = (left_row + right_row) // 2

        while True:
            if left_row > right_row:
                return False

            if matrix[middle_row][-1] == target:
                return True

            if matrix[middle_row][-1] > target:
                if bin_search_row(matrix[middle_row], target):
                    return True
                else:
                    right_row = middle_row - 1
            
            if matrix[middle_row][-1] < target:
                left_row = middle_row + 1
            
            middle_row = (left_row + right_row) // 2
            





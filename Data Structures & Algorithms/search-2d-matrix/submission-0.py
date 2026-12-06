class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # append each number to make 1-D list
        concat_list = [num for row in matrix for num in row]

        # normal binary search on list
        left = 0
        right = len(concat_list) - 1
        mid = (left + right) // 2
        while True:
            # no target
            if left > right:
                return False
            # found target
            elif concat_list[mid] == target:
                return True
            # current number too large, shorten right bound
            elif concat_list[mid] > target:
                right = mid - 1
            # current number too small, increase left bound
            elif concat_list[mid] < target:
                left = mid + 1
            
            mid = (left + right) // 2
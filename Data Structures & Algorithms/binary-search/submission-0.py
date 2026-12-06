class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        mid = (left + right) // 2

        while True:
            # invalid number
            if left > right: 
                return -1 
            # nums at mid equals target
            elif nums[mid] == target:
                return mid
            # nums at mid > target, move right = mid - 1
            elif nums[mid] > target:
                right = mid - 1
            # nums at mid < target, move left = mid + 1
            else:
                left = mid + 1
            
            # set new mid
            mid = (left + right) // 2
            
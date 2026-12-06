class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # left starts at first number
        # right starts at last number
        left_idx = 0
        right_idx = len(numbers) - 1
        # if sum of both numbers too high, move right pointer down one
        # else, move left pointer up one
        while True:
            if numbers[left_idx] + numbers[right_idx] == target:
                return [left_idx + 1, right_idx + 1]
            elif numbers[left_idx] + numbers[right_idx] > target:
                right_idx -= 1
            else:
                left_idx += 1
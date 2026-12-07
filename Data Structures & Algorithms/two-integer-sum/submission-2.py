class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Sort nums list 
        nums.sort()
        # Have two pointers start at beginning and end
        left_idx = 0
        right_idx = len(nums) - 1

        # Only return when solution is found
        while True:
            # If sum equal, return the indices of left and right pointer
            if nums[left_idx] + nums[right_idx] == target:
                return [left_idx, right_idx]

            # If sum too big, move right pointer down 1, else left pointer up 1
            if nums[left_idx] + nums[right_idx] > target:
                right_idx -= 1
            else:
                left_idx += 1
            
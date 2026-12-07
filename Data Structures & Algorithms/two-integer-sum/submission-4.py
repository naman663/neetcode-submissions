class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Keep track of original indices before sorting
        # DEBUG: nums=[-1,-2,-3,-4,-5]

        indexed_nums = []
        for idx, num in enumerate(nums):
            indexed_nums.append([num, idx])

        # Sort indexed nums list 
        indexed_nums.sort()

        # Have two pointers start at beginning and end
        left_idx = 0
        right_idx = len(nums) - 1

        # Only return when solution is found
        while True:
            # If sum equal, return the ORIGINAL indices of left and right pointer
            if indexed_nums[left_idx][0] + indexed_nums[right_idx][0] == target:
                return [indexed_nums[left_idx][1], indexed_nums[right_idx][1]]

            # If sum too big, move right pointer down 1, else left pointer up 1
            if indexed_nums[left_idx][0] + indexed_nums[right_idx][0] > target:
                right_idx -= 1
            else:
                left_idx += 1
            
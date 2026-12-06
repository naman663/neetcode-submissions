class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Loop through list
        for i in range(len(nums)):
            num_to_find = target - nums[i]
            if num_to_find in nums and nums.index(num_to_find) != i:
                if i > nums.index(num_to_find):
                    return [nums.index(num_to_find), i]
                else:
                    return [i, nums.index(num_to_find)]
        
        

        


        
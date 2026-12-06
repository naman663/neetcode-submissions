class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Start with empty hash map
        nums_hash = {}
        
        for i in range(len(nums)):
            if target - nums[i] in nums_hash:
                # If target - nums[i] is found in HM, then return index in HM, i
                return [nums_hash[target - nums[i]], i]
            else:
                # if target - nums[i] is not found IN HASH MAP, then add the number and index
                nums_hash[nums[i]] = i 
            

    
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Create new array and append each index (n times loop)
        dupl_array = []
        for i in range(len(nums)):
            # If the appended index is duplicate (in new array), True
            if nums[i] in dupl_array:
                return True
            # Not in array already, append
            dupl_array.append(nums[i])
            
        # return False outside of the loop
        return False

        
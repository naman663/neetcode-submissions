class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Use set to incrementally add each number
        nums_set = set()
        # If number just added is already in set, then return true
        for num in nums:
            if num in nums_set:
                return True
            
            nums_set.add(num)
        
        return False

        
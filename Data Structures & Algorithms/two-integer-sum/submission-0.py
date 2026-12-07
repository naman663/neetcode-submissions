class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for num in nums:
            if target-num in nums:
                return [min(nums.index(num), nums.index(target-num)), 
                max(nums.index(num), nums.index(target-num))]
        


        
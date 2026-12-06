class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        modified_nums = []
        for number in nums:
            if target-number in nums[nums.index(number)+1:]:
                for i in range(nums.index(number)+1,len(nums)):
                    modified_nums.append(nums[i])
                index1 = nums.index(number)
                index2 = modified_nums.index(target-number)+1+nums.index(number)
                return([index1,index2])

        
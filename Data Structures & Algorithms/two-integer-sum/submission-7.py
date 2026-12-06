class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_hash = {}

        # diff of target - cur num in hash, return index and hash num
        # if not in map, add number and index to map

        for i in range(len(nums)):
            # found two indices: i and hash idx
            if target - nums[i] in nums_hash:
                return [nums_hash[target-nums[i]], i]
            else:
                nums_hash[nums[i]] = i
        
        
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort in asc
        nums.sort()
        res = []

        for i, v in enumerate(nums):
            # skip dup numbers
            if i > 0 and v == nums[i-1]:
                continue
            # two sum approach excluding cur
            lp = i + 1
            rp = len(nums) - 1

            while lp < rp:
                trip_sum = nums[lp] + nums[rp] + v
                # found Solution
                if trip_sum == 0:
                    res.append([nums[lp], nums[rp], v])
                    lp += 1
                    # skip dups in lp
                    while nums[lp] == nums[lp - 1] and lp < rp:
                        lp += 1
                
                # trip_sum too big
                if trip_sum > 0:
                    rp -= 1
                # trip_sum too small
                if trip_sum < 0:
                    lp += 1
        
        return res

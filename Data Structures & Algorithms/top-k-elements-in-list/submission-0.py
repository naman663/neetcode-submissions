class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        unique_cnts = {}
        for num in nums:
            # make new element and instantiate with 0
            if num not in unique_cnts:
                unique_cnts[num] = 0
            
            # increment count of existing elem
            unique_cnts[num] += 1
        
        # sort in descender cnts order
        sorted_cnts = dict(sorted(unique_cnts.items(), key = lambda item: item[1], reverse=True))

        return list(sorted_cnts.keys())[:k]




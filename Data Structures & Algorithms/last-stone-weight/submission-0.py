import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # convert to negatives for max heap 
        stones = [-s for s in stones]

        heapq.heapify(stones)

        
        while len(stones) > 1:
            # get two max's 
            fHeaviest = heapq.heappop(stones) 
            sHeaviest = heapq.heappop(stones) 

            heapq.heappush(stones, fHeaviest - sHeaviest)

        return stones[0] * -1






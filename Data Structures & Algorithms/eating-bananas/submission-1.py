class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # k (bananas eaten per hour) is at least 1 up to max bananas in a pile
        left = 1
        right = max(piles)
        # k is naturally BOUNDED by max piles
        while True:
            k = int((left + right) / 2)

            cur_h = sum(math.ceil(pile_num / k) for pile_num in piles) 
            
            # hours in range, see if k can be smaller
            if cur_h <= h:
                if k > 1:
                    # k can be smaller
                    if sum(math.ceil(pile_num / (k - 1)) for pile_num in piles) <= h:
                        right = k - 1
                    else:
                        return k
                else:
                    return k
            # hours too large
            if cur_h > h:
                # increase k value
                left = k + 1

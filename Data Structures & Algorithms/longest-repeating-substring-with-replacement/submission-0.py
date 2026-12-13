class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {} # count chars and occs
        res = 0 # longest substring

        l = 0
        for r in range(len(s)):
            # increment occurence of char
            counts[s[r]] = 1 + counts.get(s[r], 0)
            # diff of sub length and max occ of char is within k bounds
            while ((r - l + 1) - max(counts.values())) > k:
                # move left til valid substring
                counts[s[l]] -= 1 # decrement char
                l += 1
    
            # res is max sub length
            res = max(res, r - l + 1)
        
        return res
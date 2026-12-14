class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        # Arrays of 26 letters with counts (convert to ascii)
        s1Counts, s2Counts = [0] * 26, [0] * 26
        for i in range(len(s1)):
            s1Counts[ord(s1[i]) - ord('a')] += 1
            s2Counts[ord(s2[i]) - ord('a')] += 1
        
        
        # populate amount of matches between arrays
        matches = 0
        for i in range(26):
            matches += (1 if s1Counts[i] == s2Counts[i] else 0)
        
        l = 0
        for r in range(len(s1), len(s2)):
            if matches == 26: return True # full matches, perm. guaranteed

            # adjust s2 count with character that was added
            index = ord(s2[r]) - ord('a')
            s2Counts[index] += 1

            if s1Counts[index] == s2Counts[index]:
                matches += 1 
            elif s1Counts[index] + 1 == s2Counts[index]:
                matches -= 1 
            
            # adjust s2 count with character that was dropped 
            index = ord(s2[l]) - ord('a')
            s2Counts[index] -= 1

            if s1Counts[index] == s2Counts[index]:
                matches += 1 
            elif s1Counts[index] - 1 ==  s2Counts[index]:
                matches -= 1 
            
            l += 1
        
        # did final match adjustments get to 26
        if matches == 26: 
            return True 
        else:
            return False


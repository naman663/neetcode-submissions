class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Create hash maps
        s_map = {}
        t_map = {}
        # Make sure both strings are same length, else return false
        if len(s) != len(t):
            return False
        # Loop through either string length, create a key for each letter 
        for i in range(len(s)):
            # Increment by one each time we see the letter
            s_map[s[i]] = s_map.get(s[i], 0) + 1 
            t_map[t[i]] = t_map.get(t[i], 0) + 1
        
        # Return true if maps are equal
        return s_map == t_map
        
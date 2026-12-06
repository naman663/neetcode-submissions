class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # If both strings are different lengths, return false
        if len(s) != len(t):
            return False
        
        # If some character from string s is not in string t, return False
        for char in s:
            # If char NOT in other string, return false
            # If char count isn't equal to char count in other string, return false
            if char not in t or s.count(char) != t.count(char):
                return False
        # Return true if all chars in other string
        return True
             

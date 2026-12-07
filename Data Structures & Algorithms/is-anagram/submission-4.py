class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Loop through longer string (or any if equal length)
        if len(s) >= len(t):
            for char in s:
                # If char NOT in other string, return false
                if char not in t:
                    return False
            # Return true if all chars in other string
            return True
        
        else:
            for char in t:
                # If char NOT in other string, return false
                if char not in s:
                    return False
                # Return true if all chars in other string
                return True
             

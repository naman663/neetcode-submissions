class Solution:
    def isPalindrome(self, s: str) -> bool:
        # all lowercase
        s = s.lower()

        # take out spaces and non alpha chars
        s = "".join(char for char in s if char.isalnum())

        l_idx = 0
        r_idx = len(s) - 1

        # In a loop, return True (palindrome) when left index is greater or equal to right
        # return False when characters don't equal
        while True:
            # reached all characters, return true
            if l_idx >= r_idx:
                return True
            # chars don't match
            if s[l_idx] != s[r_idx]:
                return False
            
            l_idx += 1
            r_idx -= 1




            


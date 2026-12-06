class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        # if right character, pop top element from stack
        right_chars = {
            ']': '[',
            ')': '(',
            '}': '{'
        }

        # If starts on right character, return False
        if s[0] in right_chars.keys():
            return False
        
        # Append each character
        # For every right character if stack isn't empty, pop top elem if match 
        # else, return False since top elem doesn't match
        # outside of loop return True IFF stack empty else False
        for char in s:
            if stack and char in right_chars.keys():
                if stack[-1] == right_chars[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        
        return True if not stack else False

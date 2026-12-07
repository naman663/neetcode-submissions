class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        left_chars = ['(', '{', '[']
        # loop through string
        ''' 
        - Append ALL left characters
        - If right character and top of stack is left corresponding character,
        pop 
        - If right character and top of stack IS NOT corres. char., return False
        - If empty stack (after popping), return True
        '''

        if s[0] not in left_chars:
            return False

        for char in s:
            if char in left_chars:
                st.append(char)
            else:
                if char == ')':
                    if st[-1] == '(':
                        st.pop()
                        if not st:
                            return True
                    else:
                        return False
                if char == ']':
                    if st[-1] == '[':
                        st.pop()
                        if not st:
                            return True
                    else:
                        return False
                if char == '}':
                    if st[-1] == '{':
                        st.pop()
                        if not st:
                            return True
                    else:
                        return False
        
        return False

        

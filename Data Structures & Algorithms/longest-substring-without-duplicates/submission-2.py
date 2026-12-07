class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Make new string before loop
        # Append char, if next char is within range 
        ## and non duplicate (not in string), continue
        # else, key = string, val = len(string), reset string
        # continue in the string
        # return largest value

        temp_string = ""
        uniq_strs = {}

        for i in range(len(s)):
            temp_string += s[i]
            
            if i < len(s) - 1:
                # next char not in cur string, append
                if s[i+1] not in temp_string:
                    continue
                else:
                    uniq_strs[temp_string] = len(temp_string)
                    if s[i+1] == s[i]: 
                        temp_string = "" 
                    else:
                        temp_string = s[i]
        
        return max(uniq_strs.values()) if uniq_strs else 0
            


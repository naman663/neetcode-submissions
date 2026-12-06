class Solution:

    def encode(self, strs: List[str]) -> str:
        # encode string with length and string attached
        # implement some delimiter in between ";"
        # reduces ambiguity ([], [""], [ ], etc)

        concat_string = ""

        for s in strs:
            concat_string += f"{len(s)};{s}"
        
        return concat_string

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            # find delimiter from i pos
            delimiter_pos = s.find(';', i)
            # get current length 
            cur_str_length = int(s[i : delimiter_pos])
            # append real string (decode)
            res.append(s[delimiter_pos + 1 : delimiter_pos + 1 + cur_str_length])
            # update i to next string length
            i = delimiter_pos + cur_str_length + 1
        
        return res
        
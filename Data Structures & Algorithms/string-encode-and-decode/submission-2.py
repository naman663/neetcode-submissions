class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return []
            
        concat_string = ""

        for i in range(len(strs)):
            if i < len(strs) - 1:
                # add seperator in between strings
                concat_string += strs[i] + "::;;"
            else:
                # no seperator at end of string
                concat_string += strs[i]

        return concat_string

    def decode(self, s: str) -> List[str]:
        return s.split("::;;")
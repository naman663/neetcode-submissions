class Solution:

    def encode(self, strs: List[str]) -> str:

        concat_string = ""
        for s in strs:
            concat_string += f"{len(s)}#{s}"
        return concat_string

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            delim = s.find("#", i)
            length = int(s[i:delim])
            res.append(s[delim + 1 : delim + 1 + length])
            i = delim + 1 + length
        return res
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # function to see if word is an anagram at all
        def isAnagram(s: str, t: str) -> bool:
            if len(s) != len(t):
                return False
            for char in s:
                if s.count(char) != t.count(char):
                    return False
            return True
        # variables to define
        group_anagrams = []
        anagram_map = {}
        # return if only one element
        if len(strs) == 1:
            return [list(strs)]
        anagram_map[strs[0]] = [strs[0]]
        """
        - loop through second word to end of list
        - if not already a key, then compare to key values for each key seeing if 
        anagram
            - if anagram of key then add ga[key].append(string)
            - else, add as ga[string] = string
        - 
        """
        for i in range(1,len(strs)):
            anagram_count = 0
            if strs[i] not in anagram_map.keys() or strs[i] in anagram_map.keys():
                for key,value in anagram_map.items():
                    for item in value:
                        if isAnagram(strs[i],item):
                            anagram_map[key].append(strs[i])
                            anagram_count += 1
                            break
                if anagram_count == 0:
                    anagram_map[strs[i]] = [strs[i]]
        for key,values in anagram_map.items():
            l = list()
            for value in values:
                l.append(value)
            group_anagrams.append(l)
        return group_anagrams
        
        
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Is anagram function from previous solution
        def isAnagram(s: str, t: str) -> bool:
            # Create hash maps
            s_map = {}
            t_map = {}
            # Make sure both strings are same length, else return false
            if len(s) != len(t):
                return False
            # Loop through either string length, create a key for each letter 
            for i in range(len(s)):
                # Increment by one each time we see the letter
                s_map[s[i]] = s_map.get(s[i], 0) + 1 
                t_map[t[i]] = t_map.get(t[i], 0) + 1
            
            # Return true if maps are equal
            return s_map == t_map

        # Initialize hash map
        # Pair: first unique anagram word - anagrams of word (including itself)
        anagram_hash = {}

        
        # Loop through list to accumulate hash map
        # If encountering unique word and not anagram of any key, then 
        ## make it a key and append self to value list
        # If encountering unique word and anagram to some key, append to its value list
        # After loop, return the concatnation of all the value lists
        for cur_str in strs:
            is_Anagram = False
            # is current string an anagram of any keys in the map
            for key in anagram_hash.keys():
                if isAnagram(cur_str, key):
                    is_Anagram = True
                    anagram_hash[key].append(cur_str)
                    break
            # If not anagram of some key
            if is_Anagram == False:
                anagram_hash[cur_str] = [cur_str]
        
        group = []
        for value in anagram_hash.values():
            group.append(value)
        
        return group
            

            
        
        
type AnagramKey = frozenset[tuple[str, int]]

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        keys_seen: dict[AnagramKey, list[str]] = {}
        for s in strs: 
            key = create_anagram_key(s)
            keys_seen[key] = keys_seen.get(key, []) + [s]
        
        return list(keys_seen.values())
            
# basic idea: have a mapping from a string to a congruency class of anagrams
# how to create thsi congruency class?
# basically: loop through the string, count up the occurrences in a dict. then 
# see if any keys in the existing dict match that 
# but i don't think dicts can be keys?

def create_anagram_key(str_in): 
    key_dict = {}
    for s in str_in: 
        key_dict[s] = key_dict.get(s, 0) + 1

    return frozenset(key_dict.items())
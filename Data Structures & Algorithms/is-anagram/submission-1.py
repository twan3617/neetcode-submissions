class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_s = {}
        for val_s in s:
            hash_s[val_s] = hash_s.get(val_s, 0) + 1

        hash_t = {}
        for val_t in t: 
            hash_t[val_t] = hash_t.get(val_t, 0) + 1
        
        if hash_s == hash_t:
            return True
        
        return False


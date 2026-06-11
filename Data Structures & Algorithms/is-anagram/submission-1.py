class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        lookup = {}

        for char in s:
            if char not in lookup:
                lookup[char] = 1
            else:
                lookup[char] += 1
        
        for char in t:
            if char in lookup:
                lookup[char] -= 1
            elif char not in lookup:
                return False
            if lookup[char] < 0:
                return False
        
        return True
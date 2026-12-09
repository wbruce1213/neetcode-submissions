class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sMap = {}
        for char in s:
            if sMap.get(char) is None:
                sMap[char] = 1
            else:
                sMap[char] += 1
        for char in t:
            if sMap.get(char) is None:
                return False
            else:
                sMap[char] -= 1
        for char in s:
            if sMap[char] != 0:
                return False
        return True
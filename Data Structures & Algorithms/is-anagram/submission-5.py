class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anagram1 = {}
        anagram2 = {}
        for char in s:
            anagram1[char] = anagram1.get(char, 0) + 1
    
        for char2 in t:
            anagram2[char2] = anagram2.get(char2, 0) + 1
        return anagram1 == anagram2

          
class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s = s.lower()
        firstindex = 0
        lastindex = len(s)
        while (firstindex < lastindex):
            if not clean_s[firstindex:firstindex+1].isalnum():
                firstindex += 1
                continue
            if not clean_s[lastindex:lastindex+1].isalnum():
                lastindex -= 1
                continue
            if clean_s[firstindex:firstindex+1] != clean_s[lastindex:lastindex+1]:
                return False 
            firstindex += 1
            lastindex -=1 
        return True 
        
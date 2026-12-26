class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1

        while i < j:
            while not self.isalphnum(s[i]) and i < j:
                i += 1
            while not self.isalphnum(s[j]) and j > i:
                j -= 1
            if s[i].lower() != s[j].lower(): # case insensitive
                return False
            
            i += 1
            j -= 1

        return True
            


    def isalphnum(self, c):
        return (ord('a') <= ord(c) <= ord('z') or
        ord('A') <= ord(c) <= ord('Z') or
        ord('0') <= ord(c) <= ord('9'))
        
        
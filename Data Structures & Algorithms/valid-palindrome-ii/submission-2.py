class Solution:
    def validPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1

        while i < j:
            if s[i] != s[j]:
                if not self.validsub(s[i+1 : j+1]) and not self.validsub(s[i : j]):
                    return False
                
            i += 1
            j -= 1
        
        return True
    
    def validsub(self, s):
        i, j = 0, len(s) - 1
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        
        return True
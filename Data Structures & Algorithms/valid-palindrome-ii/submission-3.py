class Solution:
    def validPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1
        
        def isPalindrome(i, j):
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            
            return True

        while i < j:
            if s[i] != s[j]:
                if not isPalindrome(i+1, j) and not isPalindrome(i, j-1):
                    return False
                
            i += 1
            j -= 1
        
        return True
    
    
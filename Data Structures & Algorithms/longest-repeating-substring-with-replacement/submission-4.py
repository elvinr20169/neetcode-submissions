class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charMap = {} # key : value, value : frequency
        l = 0
        result = 0
        for r in range(len(s)):
            charMap[s[r]] = 1 + charMap.get(s[r], 0)
            
    
            
            # r - l + 1 is the window length
            while (r - l + 1) - max(charMap.values()) > k :
                charMap[s[l]] -= 1 # reduce frequency of the previous l by 1
                l += 1
                
                

            result = max(r - l + 1, result) # result only changes when the 
                                                # when the set would have to sink

            
            

        return result

                
        
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charMap = {} # key : value, value : frequency
        l = 0
        result = 0
        replacement = 0 
        for r in range(len(s)):
            charMap[s[r]] = 1 + charMap.get(s[r], 0)
            replacement = r - l + 1 - max(charMap.values())
    
            

            while replacement > k :
                l += 1
                charMap[s[l - 1]] = -1 + charMap.get(s[l - 1], 0)
                replacement = r - l + 1 - max(charMap.values())


            result = max(r - l + 1, result) # result only changes when the 
                                                # when the set would have to sink

            
            

        return result

                
        
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {} # key : value, value : frequency
        l = 0
        result = 0
        maxf = 0
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)
            maxf = max(maxf, count.get(s[r])) # less scanning required
                                       # O(26n) > O(n) because
                                       
    
            
            # r - l + 1 is the window length
            # max function find the most frequent value in the array
            # could easily find the most frequent char
            while (r - l + 1) - maxf  > k :
                count[s[l]] -= 1 # reduce frequency of the previous l by 1
                l += 1
                
                

            result = max(r - l + 1, result) # result only changes when the 
                                                # when the set would have to sink

            
            

        return result

                
        
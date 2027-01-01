class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        need = Counter(t)
        window = Counter()
        length = float("inf")
        l2, r2 = 0, 0
        have = 0
        required = len(need) # fixed
        #have & required as variable to prevent time limit exceeding
        for r, ch in enumerate(s):
            window[ch] += 1
            if ch in need and need[ch] == window[ch]: # when the thresh/window final equals the need
                have += 1
            while required == have:

                if r - l + 1 < length:
                    length = r - l + 1
                    l2 = l
                    r2 = l + length
                 
                window[s[l]] -= 1
                if s[l] in need and need[s[l]] > window[s[l]]: # count goes below thresh
                    have -= 1
                
                l += 1
                

            
            

        return "" if length == float("inf") else s[l2 : r2]



        
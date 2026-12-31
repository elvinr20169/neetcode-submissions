class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Count, s2Count = [0] * 26, [0] * 26
        if len(s1) > len(s2):
            return False # impossible to be a substring
                         # s1 < s2 to be a valid substring
        
        for i in range(len(s1)): #the len of the shorter string is used here for reference for the matches rather than pure s2
            # non inclusive index
            s1Count[ord(s1[i]) - ord('a')] += 1
            s2Count[ord(s2[i]) - ord('a')] += 1
        
        # matches all 26
        matches = 0
        for i in range(26):
            if s1Count[i] == s2Count[i]:
                matches += 1

        # sliding window algo
        # will go to that index now rather than wait 
        l = 0
        for r in range(len(s1), len(s2)): # right pointer of the window starts at r + 1
            if matches == 26: return True
            
            index = ord(s2[r]) - ord('a')
            s2Count[index] += 1 # updating s2 frequency table / hashmap
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] + 1 == s2Count[index]: # mistmach decrements matches; in this case the if statement says:
                # your frequency could only go up and not go down
                # with right pointer possibly
                matches -= 1
            
            # only frequency which changes are from the left or right pointers in this case right pointer always moves but left pointer could move also 
            index = ord(s2[l]) - ord('a')
            s2Count[index] -= 1
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] - 1 == s2Count[index]:
                matches -= 1 # matches could only go down since you are moving the right pointer rather than advancing:
                #so kept frequency might not stay the same for the left pointer
            l += 1
        return matches == 26   # dont return false

        
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for n in nums:
            # check if it is the start of a sequence.
            if (n - 1) not in numSet: # trying to find the longest sequence
                length = 0
                while (n + length) in numSet:
                    length += 1
                longest = max(length, longest) # longest updates for each sequence start depending on how many...
        return longest    
        


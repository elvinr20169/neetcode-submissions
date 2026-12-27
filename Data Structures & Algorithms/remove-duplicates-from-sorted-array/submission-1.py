class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 1
        for r in range(1, len(nums)): #first element = unique element since nothing is on the left
                                        # by default there is count l of 1; r is the 1st pointer and l is                                           responsible for counting its like a static pointer
            if nums[r] != nums[r - 1]:
                nums[l] = nums[r]
                l += 1
        
        return l

        # slow and fast pointers
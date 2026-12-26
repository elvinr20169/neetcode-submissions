class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            while 1 <= nums[i] <= len(nums) and nums[i] != nums[nums[i] - 1]:
                # 3-4, 1-2, 2-3-> index(n-1) - value(n)
                temp = nums[nums[i] - 1]
                nums[nums[i] - 1] = nums[i] 
                nums[i] = temp
        
        # first encounter on mismatch to find the smallest value
        for i in range(len(nums)):
            if nums[i] != i + 1:
                return i + 1
        
        return len(nums) + 1
                
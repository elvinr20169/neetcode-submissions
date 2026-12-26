class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {} # diff - index map
        
        for i, num in enumerate(nums):
            diff = target - num
            if diff in map:
                return [map[diff], i] # diff < i so diff goes first for the index

            map[num] = i


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        listMap = {} # key : value , value : index

        for i, num in enumerate(nums):
            diff = target - nums[i]
            if diff in listMap:
                return [listMap[diff], i]
            
            listMap[nums[i]] = i # not necessarily mapping diff but actually mapping nums in hopes 
                                 # of finding diff from the map

        
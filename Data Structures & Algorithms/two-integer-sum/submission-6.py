class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        listMap = {} # key : value , value : index

        for i, num in enumerate(nums):
            diff = target - num
            if diff in listMap:
                return [listMap[diff], i]
            
            listMap[num] = i

        
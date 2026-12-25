class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        map = {}
        result = []

        for num in nums:
            map[num] = 1 + map.get(num, 0)

        for i, j in map.items():
            if j > len(nums) // 3:
                result.append(i)

        
        return result
            
        


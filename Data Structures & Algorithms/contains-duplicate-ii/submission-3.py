class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        hashmap = {} # key : value , value : index

        for i in range(len(nums)):
            if nums[i] in hashmap and abs(i - hashmap[nums[i]]) <= k: # note that you check for the element in k + 1 rather than within the window itself 
                return True
            hashmap[nums[i]] = i
        
        return False
        
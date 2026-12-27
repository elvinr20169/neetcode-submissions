class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i in range(len(nums)):
            a = nums[i]
            if a > 0:
                break # return nothing because you cannot add up to 0
            if i > 0 and a == nums[i - 1]:
                continue
            
            l = i + 1
            r = len(nums) - 1

            while l < r:
                threeSum = a + nums[l] + nums[r]

                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    result.append([a, nums[l], nums[r]])
                    r, l = r - 1, l + 1
                    # do check only after adding to result to avoid duplicates in the resulting array 
                    while l < r and nums[l] == nums[l - 1]: # check on the left pointer for duplicates

                        l += 1
                # could do left and right or even both left and right skip as long as within 
                # a pass the two sum is found to cancel out the 'a'
                
                    
            
        return result  
                    

            
        
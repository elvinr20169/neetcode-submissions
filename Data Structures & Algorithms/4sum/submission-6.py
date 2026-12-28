class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result, quad = [], []
        

        def kSum(k, start, target):
            if k == 2:
                l, r = start, len(nums) - 1
                while l < r:
                    if nums[l] + nums[r] < target:
                        l += 1
                    elif nums[l] + nums[r] > target:
                        r -= 1
                    else: 
                        result.append(quad + [nums[l], nums[r]])
                        l += 1
                        r -= 1

                        # avoid duplicates in both left and right pointer 
                        while l < r and nums[l] == nums[l - 1]:
                            l += 1
                        while l < r and nums[r] == nums[r + 1]:
                            r -= 1
                return # if k == 2 it doesnt even execute the for loop and just returns early  for the pop of the next j position
            
            # new iteration only starts for the outer loop once the j pointer reaches the rightmost possible with 
            #l and r pointers
            for i in range(start, len(nums) - k + 1): # outer loop is i and recursion loops is j + the 2 sum approach 
                if i > start and nums[i] == nums[i - 1]:
                    continue
                quad.append(nums[i]) # the appending depends on if last else in base case is satisfied
                kSum(k - 1, i + 1, target - nums[i]) # nums[i] could be a, b -> determines new target
                                                    # target varies also across various sub problems
                                                    #note for (k - 1) @ k = 3 you have to reserve 2 at the left most side for the left and right pointer so len is ended much earlier
                quad.pop() # quad pops happen after base case is reached and sub functional call is ended early

        kSum(4, 0, target)
        return result

       

    






        
class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result = []
        i, j = 0, len(nums) - 1

        for i in range(len(nums)):

            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            for j in range(i + 1, len(nums)):

                # initially i = 0 & j = i + 1
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                l = j + 1 # same as i + 2
                r = len(nums) - 1

                while l < r:
                    foursome = nums[i] + nums[j] + nums[l] + nums[r]

                    if foursome == target:
                        result.append([nums[i], nums[j], nums[r], nums[l]])
                        r, l = r - 1, l + 1

                        while l < r and nums[l] == nums[l - 1]:
                            l += 1 
                    elif foursome < target:
                        l += 1
                    else:
                        r -= 1

        return result





        
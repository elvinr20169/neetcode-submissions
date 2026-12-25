class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cnt1, cnt2 = 0, 0
        num1, num2 = 0, 0 #at most 2 candidates
        
        result = []
        # determining candidate
        for num in nums:
            if num1 == num:
                cnt1 += 1
            elif num2 == num:
                cnt2 += 1
            elif cnt1 == 0:
                num1 = num
                cnt1 = 1
            elif cnt2 == 0:
                num2 = num
                cnt2 = 1
            else:
                cnt1, cnt2 = cnt1 - 1, cnt2 - 1

        # detemining actual frequency       
        cnt1, cnt2 = 0, 0
        for num in nums:
            if num1 == num:
                cnt1 += 1
            if num2 == num:
                cnt2 += 1

        
        if cnt1 > len(nums) // 3:
            result.append(num1)
        if cnt2 > len(nums) // 3:
            result.append(num2)

        return result
            
            
        


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = collections.deque()
        l = r = 0

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]: # q for non empty que & q[-1] right mostvalue from the q comparison with nums[r] which you would have to insert
                q.pop() # right pop
            
            
            q.append(r) # appending the double sided queue with new index after the popping

            #remove left index from the que if the it out of bound with the window
            if l > q[0]: # q[0] is out of the window
                q.popleft()

            if (r + 1) >= k: # edge case for adding  
                # when to append 
                output.append(nums[q[0]]) # so you append the result "output" with the leftmost index in the queue this only happens if r + 1 >= k which is the window length 
                # once you append the output you move the window in the next pios
                l += 1
            r += 1
        
        return output


    # indexes [0]
    # []
    # [1, 2, 3]
    # [1, 2, 3, 4] 
    # [2, 3, 4] -> only pop left when value exceeds
    # result [2, 2]

    # r = 4
    # l = 2

        
class Solution:
    def majorityElement(self, nums):
        ctr = 0
        for i in nums:
            if ctr == 0:
                ctr = 1
                el = i
            
            elif el == i:
                ctr += 1

            else:
                ctr -= 1

        return el                 
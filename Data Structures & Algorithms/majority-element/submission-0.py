class Solution:
    def majorityElement(self, nums):
        hashmap = {}
        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1    
        
        for key in hashmap:
            if hashmap[key] > (len(nums) // 2):
                return key

       
      
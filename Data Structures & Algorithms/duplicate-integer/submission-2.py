class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        res = set()

        for i in nums:
            res.add(i)

        if(len(nums) != len(res)):
            return True

        return False 
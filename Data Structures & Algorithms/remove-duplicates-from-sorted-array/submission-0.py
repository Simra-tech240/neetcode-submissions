class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 1                               # next spot for a new unique value
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:      # different from the previous number
                nums[k] = nums[i]           # place it at the next free spot
                k += 1
        return k
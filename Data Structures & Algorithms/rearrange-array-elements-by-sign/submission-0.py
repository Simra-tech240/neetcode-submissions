class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        ans = [0] * len(nums)

        negindex = 1
        posindex = 0

        for i in range(len(nums)):
            if nums[i] < 0:
                ans[negindex] = nums[i]
                negindex += 2

            else:
                ans[posindex] = nums[i]
                posindex += 2

        return ans

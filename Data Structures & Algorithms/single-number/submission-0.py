class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        outInt = 0
        for i in range(len(nums)):
            outInt = outInt ^ nums[i]

        return outInt
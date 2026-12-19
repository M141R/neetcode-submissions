class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        final_count = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
                final_count = max(final_count, count)
            if nums[i] == 0:
                count = 0
        return final_count
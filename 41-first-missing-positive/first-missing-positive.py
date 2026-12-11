class Solution(object):
    def firstMissingPositive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)

        # Place each number x in [1, n] at index x - 1
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                target = nums[i] - 1
                nums[i], nums[target] = nums[target], nums[i]

        # Find the first index i where expected value (i + 1) is missing
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        # All integers from 1 to n are present
        return n + 1
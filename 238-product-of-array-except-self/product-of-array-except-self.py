class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        answer = [1] * n

        # Left pass: answer[i] stores product of all elements to the left of i
        for i in range(1, n):
            answer[i] = answer[i - 1] * nums[i - 1]

        # Right pass: accumulate suffix product and multiply into answer[i]
        suffix = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]

        return answer
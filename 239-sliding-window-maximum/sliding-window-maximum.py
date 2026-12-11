from collections import deque

class Solution(object):
    def maxSlidingWindow(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        dq = deque()  # stores indices in decreasing order of nums[idx]
        result = []

        for i, val in enumerate(nums):
            # 1. Remove indices that are out of the current window [i - k + 1, i]
            if dq and dq[0] <= i - k:
                dq.popleft()

            # 2. Remove smaller elements from the back; they won't be needed
            while dq and nums[dq[-1]] <= val:
                dq.pop()

            # 3. Add current index
            dq.append(i)

            # 4. Record max once the first full window of size k is reached
            if i >= k - 1:
                result.append(nums[dq[0]])

        return result
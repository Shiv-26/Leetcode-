class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []
        subset = []

        def dfs(i):
            if i == len(nums):
                res.append(subset[:])  # Append a copy of the current subset
                return

            # Decision 1: Include nums[i]
            subset.append(nums[i])
            dfs(i + 1)

            # Decision 2: Exclude nums[i] (backtrack)
            subset.pop()
            dfs(i + 1)

        dfs(0)
        return res
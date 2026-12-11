class Solution(object):
    def maxCoins(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        arr = [1] + nums + [1]
        m = len(arr)
        dp = [[0] * m for _ in range(m)]

        for gap in range(2, m):
            for left in range(m - gap):
                right = left + gap
                best = 0
                for k in range(left + 1, right):
                    coins = (
                        dp[left][k]
                        + dp[k][right]
                        + arr[left] * arr[k] * arr[right]
                    )
                    if coins > best:
                        best = coins
                dp[left][right] = best

        return dp[0][m - 1]
class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        low, high = 1, max(piles)

        while low < high:
            mid = low + (high - low) // 2
            hours_needed = sum((pile + mid - 1) // mid for pile in piles)

            if hours_needed <= h:
                high = mid
            else:
                low = mid + 1

        return low
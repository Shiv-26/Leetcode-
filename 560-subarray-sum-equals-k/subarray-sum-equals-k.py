class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        prefix_sum = 0
        count = 0
        freq = {0: 1}

        for num in nums:
            prefix_sum += num
            target = prefix_sum - k
            if target in freq:
                count += freq[target]
            freq[prefix_sum] = freq.get(prefix_sum, 0) + 1

        return count
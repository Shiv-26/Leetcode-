class Solution(object):
    def countSmaller(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        counts = [0] * n
        indexed = [(val, idx) for idx, val in enumerate(nums)]

        def merge_sort(arr):
            if len(arr) <= 1:
                return arr

            mid = len(arr) // 2
            left = merge_sort(arr[:mid])
            right = merge_sort(arr[mid:])

            merged = []
            i = j = 0

            while i < len(left) and j < len(right):
                if left[i][0] <= right[j][0]:
                    # `j` elements from `right` have already been merged before `left[i]`.
                    # Each of those `j` elements is strictly smaller than `left[i]`
                    # and originally appeared after `left[i]`.
                    counts[left[i][1]] += j
                    merged.append(left[i])
                    i += 1
                else:
                    merged.append(right[j])
                    j += 1

            # Any remaining elements in `left` are greater than ALL `j` elements in `right`,
            # which all appeared after them in the original array.
            while i < len(left):
                counts[left[i][1]] += j
                merged.append(left[i])
                i += 1

            merged.extend(right[j:])
            return merged

        merge_sort(indexed)
        return counts
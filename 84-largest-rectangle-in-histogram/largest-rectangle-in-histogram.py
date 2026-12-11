class Solution(object):
    def largestRectangleArea(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        stack = []
        max_area = 0
        n = len(heights)

        for i in range(n + 1):
            curr_height = heights[i] if i < n else 0
            while stack and heights[stack[-1]] >= curr_height:
                h = heights[stack.pop()]
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, h * width)
            stack.append(i)

        return max_area
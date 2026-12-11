from collections import Counter, defaultdict

class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        if not s or not t or len(s) < len(t):
            return ""

        need = Counter(t)
        required = len(need)

        left = 0
        formed = 0
        window = defaultdict(int)

        # (window_length, left_index, right_index)
        best = (float("inf"), 0, 0)

        for right, ch in enumerate(s):
            window[ch] += 1

            if ch in need and window[ch] == need[ch]:
                formed += 1

            while left <= right and formed == required:
                length = right - left + 1
                if length < best[0]:
                    best = (length, left, right)

                left_ch = s[left]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    formed -= 1
                left += 1

        return "" if best[0] == float("inf") else s[best[1]:best[2] + 1]
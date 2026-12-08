class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        count = {}
        left = 0
        max_freq = 0
        ans = 0

        for right in range(len(s)):
            ch = s[right]
            count[ch] = count.get(ch, 0) + 1
            if count[ch] > max_freq:
                max_freq = count[ch]

            # Shrink window while replacements needed exceed k
            while (right - left + 1) - max_freq > k:
                left_ch = s[left]
                count[left_ch] -= 1
                left += 1

            window_len = right - left + 1
            if window_len > ans:
                ans = window_len

        return ans
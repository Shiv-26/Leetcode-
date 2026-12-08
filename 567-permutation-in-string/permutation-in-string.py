class Solution(object):
    def checkInclusion(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        len1, len2 = len(s1), len(s2)
        if len1 > len2:
            return False

        s1_count = [0] * 26
        s2_count = [0] * 26

        for i in range(len1):
            s1_count[ord(s1[i]) - ord('a')] += 1
            s2_count[ord(s2[i]) - ord('a')] += 1

        matches = sum(1 for i in range(26) if s1_count[i] == s2_count[i])
        if matches == 26:
            return True

        for right in range(len1, len2):
            # Add incoming character on the right
            idx_add = ord(s2[right]) - ord('a')
            s2_count[idx_add] += 1
            if s2_count[idx_add] == s1_count[idx_add]:
                matches += 1
            elif s2_count[idx_add] - 1 == s1_count[idx_add]:
                matches -= 1

            # Remove outgoing character on the left
            idx_rem = ord(s2[right - len1]) - ord('a')
            s2_count[idx_rem] -= 1
            if s2_count[idx_rem] == s1_count[idx_rem]:
                matches += 1
            elif s2_count[idx_rem] + 1 == s1_count[idx_rem]:
                matches -= 1

            if matches == 26:
                return True

        return False
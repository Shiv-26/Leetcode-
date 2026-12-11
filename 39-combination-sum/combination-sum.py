class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        candidates.sort()
        res = []
        path = []

        def backtrack(start, remaining):
            if remaining == 0:
                res.append(list(path))
                return

            for i in range(start, len(candidates)):
                val = candidates[i]
                if val > remaining:
                    break
                path.append(val)
                backtrack(i, remaining - val)
                path.pop()

        backtrack(0, target)
        return res
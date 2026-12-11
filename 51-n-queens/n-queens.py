class Solution(object):
    def solveNQueens(self, n):
        """
        :type n: int
        :rtype: List[List[str]]
        """
        res = []
        board = [["."] * n for _ in range(n)]
        cols = set()
        diag1 = set()  # r - c
        diag2 = set()  # r + c

        def backtrack(r):
            if r == n:
                res.append(["".join(row) for row in board])
                return

            for c in range(n):
                d1 = r - c
                d2 = r + c
                if c in cols or d1 in diag1 or d2 in diag2:
                    continue

                board[r][c] = "Q"
                cols.add(c)
                diag1.add(d1)
                diag2.add(d2)

                backtrack(r + 1)

                board[r][c] = "."
                cols.remove(c)
                diag1.remove(d1)
                diag2.remove(d2)

        backtrack(0)
        return res
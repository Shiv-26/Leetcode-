from collections import deque

class Solution(object):
    def pacificAtlantic(self, heights):
        """
        :type heights: List[List[int]]
        :rtype: List[List[int]]
        """
        if not heights or not heights[0]:
            return []

        rows, cols = len(heights), len(heights[0])
        pacific_visited = [[False] * cols for _ in range(rows)]
        atlantic_visited = [[False] * cols for _ in range(rows)]

        pacific_q = deque()
        atlantic_q = deque()

        # Seed top/bottom edges
        for c in range(cols):
            pacific_visited[0][c] = True
            pacific_q.append((0, c))

            atlantic_visited[rows - 1][c] = True
            atlantic_q.append((rows - 1, c))

        # Seed left/right edges
        for r in range(rows):
            pacific_visited[r][0] = True
            pacific_q.append((r, 0))

            atlantic_visited[r][cols - 1] = True
            atlantic_q.append((r, cols - 1))

        def bfs(queue, visited):
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            while queue:
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and not visited[nr][nc]
                        and heights[nr][nc] >= heights[r][c]
                    ):
                        visited[nr][nc] = True
                        queue.append((nr, nc))

        bfs(pacific_q, pacific_visited)
        bfs(atlantic_q, atlantic_visited)

        result = []
        for r in range(rows):
            for c in range(cols):
                if pacific_visited[r][c] and atlantic_visited[r][c]:
                    result.append([r, c])

        return result
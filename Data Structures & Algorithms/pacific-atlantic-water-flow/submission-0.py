from typing import List


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []

        rows, cols = len(heights), len(heights[0])
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        def reachable(starts):
            visited = set(starts)
            stack = list(visited)

            while stack:
                row, col = stack.pop()

                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and (nr, nc) not in visited
                        and heights[nr][nc] >= heights[row][col]
                    ):
                        visited.add((nr, nc))
                        stack.append((nr, nc))

            return visited

        pacific = reachable(
            [(0, col) for col in range(cols)]
            + [(row, 0) for row in range(rows)]
        )
        atlantic = reachable(
            [(rows - 1, col) for col in range(cols)]
            + [(row, cols - 1) for row in range(rows)]
        )

        return [[row, col] for row, col in pacific & atlantic]
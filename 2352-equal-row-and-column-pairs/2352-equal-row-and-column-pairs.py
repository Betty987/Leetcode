from collections import Counter

class Solution(object):
    def equalPairs(self, grid):
        n = len(grid)
        # count each row; a tuple can be a dictionary key, a list can't
        row_counts = Counter(tuple(row) for row in grid)

        pairs = 0
        for c in range(n):
            # build column c as a tuple, then see how many rows match it
            column = tuple(grid[r][c] for r in range(n))
            pairs += row_counts[column]
        return pairs

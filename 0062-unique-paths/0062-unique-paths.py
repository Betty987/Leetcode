class Solution(object):
    def uniquePaths(self, m, n):
        """
        :type m: int
        :type n: int
        :rtype: int
        """
        #m rows n cols
        grid=[[1]*n for _ in range(m)] # make a grid of 1s[1, 1,1]

        for r in range(1,m):
            for c in range(1,n):
                grid[r][c]=grid[r-1][c]+grid[r][c-1] # ways to reach a cell=ways to reach the above +ways to reach left cell
        return grid[m-1][n-1] #bottom right cell
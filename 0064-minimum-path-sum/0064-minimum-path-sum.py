class Solution(object):
    def minPathSum(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        row,col=len(grid),len(grid[0])

         #1. TOP ROW (row 0): the only way in is from the LEFT
        #    loop c from 1 to the end of the row:
        #        this cell += the cell to its left
        
        for c in range(1,col):
            grid[0][c]+=grid[0][c-1]

        #  LEFT COLUMN (col 0): the only way in is from ABOVE
        #    loop r from 1 to the bottom:
        #        this cell += the cell above it

        for r in range(1,row):
            grid[r][0]+=grid[r-1][0]
        # 3. EVERY OTHER CELL: the cheaper way in, plus itself
        #    loop r from 1 to the bottom:
        #        loop c from 1 to the end of the row:
        #            this cell += min(the cell above, the cell to the left)
        for r in range(1,row):
            for c in range(1,col):
                grid[r][c]+=min(grid[r-1][c],grid[r][c-1])
        # 4. return the bottom-right cell
        return grid[row-1][col-1]

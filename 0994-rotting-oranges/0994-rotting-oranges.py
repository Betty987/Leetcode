from collections import deque
class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        rows,cols=len(grid),len(grid[0])
        queue=deque()
        fresh=0
        minutes=0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==2:
                    queue.append((r,c))
                elif grid[r][c]==1:
                    fresh+=1
        while queue and fresh>0: 
            for _ in range(len(queue)): # batch rotten in 1 minute
                row,col=queue.popleft() #rotten
                neighbors=[(row-1,col),(row+1,col),(row,col-1),(row,col+1)]
                for newrow,newcol in neighbors: #neighbors of rotten
                    if 0<=newrow<rows and 0<=newcol<cols and grid[newrow][newcol]==1: #if the neighbor is inside the grid and fresh
                        grid[newrow][newcol]=2 # rot it
                        fresh-=1
                        queue.append((newrow,newcol)) #add this to the queue
            minutes+=1
        return minutes if fresh==0 else -1

                


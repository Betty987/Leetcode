from collections import deque
class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        count=0
        rows,cols=len(grid),len(grid[0])
        #scan the grid
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]=="1": #found an island so count it and sink it so that it dowesn't get counted again
                    count+=1
                    grid[r][c]="0"
                    queue = deque([(r,c)]) #add it to a queue so we will explore its neightbors
                    while queue:
                        row,col=queue.popleft()
                        neighbors=[
                            (row,col-1), #left
                            (row,col+1), #right
                            (row-1,col), #up
                            (row+1,col) #down
                        ]
                        for new_row,new_col in neighbors:
                            if 0<=new_row<rows and 0<=new_col<cols and grid[new_row][new_col]=="1": #if neighbors are within the grid are one we sink them and explore their neightbors too
                                grid[new_row][new_col]="0"
                                queue.append((new_row,new_col))
        return count

                        
                    
                
                
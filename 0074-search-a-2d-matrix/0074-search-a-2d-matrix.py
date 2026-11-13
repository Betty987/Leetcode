class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        
        rows,cols=len(matrix),len(matrix[0])
        left,right=0,rows*cols-1
        while left<=right:
            mid=(left+right)//2
            value_at_mid=matrix[mid//cols][mid%cols]
            if value_at_mid==target:
                return True
            elif target>value_at_mid:
                left=mid+1
            else:
                right=mid-1
        return False
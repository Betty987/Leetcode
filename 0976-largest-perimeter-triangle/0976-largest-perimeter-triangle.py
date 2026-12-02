class Solution:
    def largestPerimeter(self, nums: list[int]) -> int:
        #sort in descending order
        nums.sort(reverse=True)

        for i in range(len(nums)-2): # we need three numbers, we wont go to the last index since it will be out of iindex if we check the next
            longest=nums[i]
            middle=nums[i+1]
            shortest=nums[i+2]

            if middle+shortest>longest: #it is a triangle
                return longest+middle+shortest #perimeter
        return 0 #can't form a traingle
                 

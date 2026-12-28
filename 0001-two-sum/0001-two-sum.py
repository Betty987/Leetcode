class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {} #value->index
        for i,num in enumerate(nums):
            if target-num in seen:
                return [seen[target-num],i]
            seen[num]=i

#2-0
#

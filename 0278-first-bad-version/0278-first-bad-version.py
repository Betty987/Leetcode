# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution(object):
    def firstBadVersion(self, n):
        # versions go good, good, ..., bad, bad: find the first bad one
        left, right = 1, n
        while left < right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid        # mid could be the first bad one, so keep it
            else:
                left = mid + 1     # first bad version is after mid
        return left
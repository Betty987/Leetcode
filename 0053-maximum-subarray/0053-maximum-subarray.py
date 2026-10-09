class Solution(object):
    def maxSubArray(self, nums):

        def best_crossing_sum(start, middle, end):
            # Start at the left side of the split.
            current_sum = nums[middle]
            best_left_sum = current_sum

            index = middle - 1
            while index >= start:
                current_sum += nums[index]
                best_left_sum = max(best_left_sum, current_sum)
                index -= 1

            # Start at the right side of the split.
            current_sum = nums[middle + 1]
            best_right_sum = current_sum

            index = middle + 2
            while index <= end:
                current_sum += nums[index]
                best_right_sum = max(best_right_sum, current_sum)
                index += 1

            return best_left_sum + best_right_sum

        def solve(start, end):
            if start == end:
                return nums[start]

            middle = (start + end) // 2

            left_answer = solve(start, middle)
            right_answer = solve(middle + 1, end)
            crossing_answer = best_crossing_sum(start, middle, end)

            return max(left_answer, right_answer, crossing_answer)

        return solve(0, len(nums) - 1)
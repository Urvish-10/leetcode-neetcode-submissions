from typing import List


class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_of_extremes(is_max: bool) -> int:
            # For each i, count subarrays where nums[i] is the max (or min),
            # using strict comparison on the left and non-strict on the right
            # so that ties are attributed to exactly one element.
            left = [0] * n   # number of choices for the left endpoint
            right = [0] * n  # number of choices for the right endpoint
            stack = []

            for i in range(n):
                while stack and (nums[stack[-1]] <= nums[i] if is_max else nums[stack[-1]] >= nums[i]):
                    stack.pop()
                left[i] = i - (stack[-1] if stack else -1)
                stack.append(i)

            stack.clear()
            for i in range(n - 1, -1, -1):
                while stack and (nums[stack[-1]] < nums[i] if is_max else nums[stack[-1]] > nums[i]):
                    stack.pop()
                right[i] = (stack[-1] if stack else n) - i
                stack.append(i)

            return sum(nums[i] * left[i] * right[i] for i in range(n))

        return sum_of_extremes(True) - sum_of_extremes(False)
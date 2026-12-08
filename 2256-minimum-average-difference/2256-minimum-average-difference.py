from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        best_diff = float('inf')
        best_index = 0

        for i, num in enumerate(nums):
            left += num
            left_avg = left // (i + 1)

            right_count = n - i - 1
            right_avg = (total - left) // right_count if right_count else 0

            diff = abs(left_avg - right_avg)
            if diff < best_diff:   # strict < keeps the smallest index on ties
                best_diff = diff
                best_index = i

        return best_index
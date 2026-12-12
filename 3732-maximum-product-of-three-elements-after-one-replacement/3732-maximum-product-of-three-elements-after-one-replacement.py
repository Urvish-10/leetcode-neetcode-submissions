from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0  # two largest absolute values

        for x in nums:
            x = abs(x)
            if x > first:
                first, second = x, first
            elif x > second:
                second = x

        return first * second * 100000
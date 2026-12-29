from typing import List
import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # No edges: place smaller scores first
        if not edges:
            return sum(i * s for i, s in enumerate(sorted(score), 1))

        # pre[v] = bitmask of nodes that must come before v
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        size = 1 << n
        masks = np.arange(size, dtype=np.int32)

        # popcount of every mask
        count = np.zeros(size, dtype=np.int8)
        for i in range(n):
            count[1 << i : 1 << (i + 1)] = count[: 1 << i] + 1

        dp = np.full(size, -1, dtype=np.int32)  # -1 = unreachable
        dp[0] = 0

        for k in range(n):
            layer = masks[(count == k) & (dp >= 0)]
            for v in range(n):
                bit = 1 << v
                # v is unused and all its prerequisites are placed
                cur = layer[((layer & bit) == 0) & ((layer & pre[v]) == pre[v])]
                nxt = cur | bit
                dp[nxt] = np.maximum(dp[nxt], dp[cur] + score[v] * (k + 1))

        return int(dp[size - 1])
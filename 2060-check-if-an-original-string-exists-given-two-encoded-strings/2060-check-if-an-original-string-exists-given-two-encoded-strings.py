from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # diff > 0: s1 is ahead by diff unmatched (wildcard) characters
            # diff < 0: s2 is ahead by -diff unmatched characters
            if i == n and j == m:
                return diff == 0

            # Expand a number in s1
            if i < n and s1[i].isdigit():
                num, k = 0, i
                while k < n and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + num):
                        return True
                return False

            # Expand a number in s2
            if j < m and s2[j].isdigit():
                num, k = 0, j
                while k < m and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - num):
                        return True
                return False

            if diff > 0:
                # A letter in s2 consumes one wildcard from s1
                return j < m and dfs(i, j + 1, diff - 1)

            if diff < 0:
                # A letter in s1 consumes one wildcard from s2
                return i < n and dfs(i + 1, j, diff + 1)

            # diff == 0: both letters must match
            return i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)
from typing import List

class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)

        cover = [0] * (n + 1)

        # Mark coverage of existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                cover[left] += 1
                cover[right + 1] -= 1

        active = 0
        ans = 0

        for i in range(n):
            active += cover[i]

            if active > 0:
                continue

            # Place additional bulb at i + 1 (or i at the end)
            pos = min(i + 1, n - 1)

            left = max(0, pos - 1)
            right = min(n - 1, pos + 1)

            ans += 1
            cover[left] += 1
            cover[right + 1] -= 1

            active += 1

        return ans
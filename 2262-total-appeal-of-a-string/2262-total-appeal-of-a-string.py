class Solution:
    def appealSum(self, s: str) -> int:
        last = {}      # most recent 1-based position of each character
        current = 0    # total appeal of substrings ending at this position
        total = 0

        for i, ch in enumerate(s, 1):
            current += i - last.get(ch, 0)
            last[ch] = i
            total += current

        return total
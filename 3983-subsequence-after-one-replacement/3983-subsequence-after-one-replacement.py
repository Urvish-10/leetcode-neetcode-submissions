class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)

        if n > len(t):
            return False

        i = j = 0

        for c in t:
            # Match with at most one replacement
            if j < n and s[j] == c:
                j += 1

            # Use the replacement at the current position
            j = max(j, i + 1)

            # Match without replacement
            if i < n and s[i] == c:
                i += 1

            if j >= n:
                return True

        return False
from typing import List

class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        i = 0
        for w in words:
            # the next word must match s at the current position
            if not s.startswith(w, i):
                return False
            i += len(w)
            if i == len(s):
                return True   # s ends exactly at a word boundary
            if i > len(s):
                return False
        return False          # ran out of words before covering s
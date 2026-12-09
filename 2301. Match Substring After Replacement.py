You are given two strings s and sub. You are also given a 2D character array mappings where mappings[i] = [oldi, newi] indicates that you may perform the following operation any number of times:

Replace a character oldi of sub with newi.
Each character in sub cannot be replaced more than once.

Return true if it is possible to make sub a substring of s by replacing zero or more characters according to mappings. Otherwise, return false.

A substring is a contiguous non-empty sequence of characters within a string.

from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = set((a, b) for a, b in mappings)

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            ok = True

            for j in range(m):
                if sub[j] == s[i + j]:
                    continue

                if (sub[j], s[i + j]) not in allowed:
                    ok = False
                    break

            if ok:
                return True

        return False

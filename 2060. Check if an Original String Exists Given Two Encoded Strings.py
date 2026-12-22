An original string, consisting of lowercase English letters, can be encoded by the following steps:

Arbitrarily split it into a sequence of some number of non-empty substrings.
Arbitrarily choose some elements (possibly none) of the sequence, and replace each with its length (as a numeric string).
Concatenate the sequence as the encoded string.
For example, one way to encode an original string "abcdefghijklmnop" might be:

Split it as a sequence: ["ab", "cdefghijklmn", "o", "p"].
Choose the second and third elements to be replaced by their lengths, respectively. The sequence becomes ["ab", "12", "1", "p"].
Concatenate the elements of the sequence to get the encoded string: "ab121p".
Given two encoded strings s1 and s2, consisting of lowercase English letters and digits 1-9 (inclusive), return true if there exists an original string that could be encoded as both s1 and s2. Otherwise, return false.

Note: The test cases are generated such that the number of consecutive digits in s1 and s2 does not exceed 3.

from functools import cache
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        @cache
        def dfs(i, j, d):
            if i == len(s1) and j == len(s2):
                return d == 0

            for s, p, sign in [(s1, i, 1), (s2, j, -1)]:
                num = 0
                for k in range(p, min(p + 3, len(s))):
                    if not s[k].isdigit(): break
                    num = num * 10 + int(s[k])
                    if (dfs(k + 1, j, d + num) if sign == 1
                        else dfs(i, k + 1, d - num)):
                        return True

            if d > 0 and j < len(s2) and s2[j].isalpha():
                return dfs(i, j + 1, d - 1)
            if d < 0 and i < len(s1) and s1[i].isalpha():
                return dfs(i + 1, j, d + 1)
            if d == 0 and i < len(s1) and j < len(s2):
                return s1[i] == s2[j] and dfs(i + 1, j + 1, 0)
            return False

        return dfs(0, 0, 0)

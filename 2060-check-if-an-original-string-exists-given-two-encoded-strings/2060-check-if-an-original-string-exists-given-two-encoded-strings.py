from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def get_lengths(s: str, idx: int) -> list[tuple[int, int]]:
            res = []
            val = 0
            k = 0
            while idx + k < len(s) and s[idx + k].isdigit():
                val = val * 10 + int(s[idx + k])
                k += 1
                res.append((val, idx + k))
            return res

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if i < n1 and s1[i].isdigit():
                for length, ni in get_lengths(s1, i):
                    if dp(ni, j, diff + length):
                        return True
                return False

            if j < n2 and s2[j].isdigit():
                for length, nj in get_lengths(s2, j):
                    if dp(i, nj, diff - length):
                        return True
                return False

            if diff > 0:
                return j < n2 and dp(i, j + 1, diff - 1)
            if diff < 0:
                return i < n1 and dp(i + 1, j, diff + 1)

            return i < n1 and j < n2 and s1[i] == s2[j] and dp(i + 1, j + 1, 0)

        return dp(0, 0, 0)
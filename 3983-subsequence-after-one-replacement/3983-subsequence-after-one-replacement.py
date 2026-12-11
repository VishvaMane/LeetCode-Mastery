class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False

        pref = [-1] * m
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                break
            pref[i] = j
            j += 1

        if pref[-1] != -1:
            return True

        suff = [-1] * m
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        for i in range(m):
            left = pref[i - 1] if i > 0 else -1
            right = suff[i + 1] if i + 1 < m else n
            if i > 0 and left == -1:
                continue
            if i + 1 < m and right == -1:
                continue
            if left + 1 <= right - 1:
                return True

        return False
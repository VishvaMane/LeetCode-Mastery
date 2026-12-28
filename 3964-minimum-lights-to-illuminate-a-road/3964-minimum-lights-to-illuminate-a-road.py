class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1

        cur = 0
        for i in range(n):
            cur += diff[i]
            diff[i] = cur

        ans = 0
        i = 0
        while i < n:
            if diff[i] == 0:
                ans += 1
                i += 3
            else:
                i += 1

        return ans
class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        prereq_mask = [0] * n
        for u, v in edges:
            prereq_mask[v] |= 1 << u

        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            cur = dp[mask]
            if cur == -1:
                continue
            pos = mask.bit_count() + 1
            for i in range(n):
                bit = 1 << i
                if not (mask & bit) and (mask & prereq_mask[i]) == prereq_mask[i]:
                    nmask = mask | bit
                    val = cur + score[i] * pos
                    if val > dp[nmask]:
                        dp[nmask] = val

        return dp[size - 1]
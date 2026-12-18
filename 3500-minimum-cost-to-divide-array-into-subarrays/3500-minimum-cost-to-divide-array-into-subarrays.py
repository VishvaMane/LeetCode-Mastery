class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            ci = pref_cost[i]
            ni = pref_nums[i]
            best = INF
            for j in range(i):
                val = dp[j] + (ni + k) * (ci - pref_cost[j])
                if val < best:
                    best = val
            dp[i] = best + k * (pref_cost[n] - ci)

        return dp[n]
class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left_len[i]: length of arithmetic subarray ending at i with diff = nums[i] - nums[i - 1]
        left_len = [2] * n
        left_len[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left_len[i] = left_len[i - 1] + 1

        # right_len[i]: length of arithmetic subarray starting at i with diff = nums[i + 1] - nums[i]
        right_len = [2] * n
        right_len[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right_len[i] = right_len[i + 1] + 1

        ans = 2
        for i in range(n):
            if i > 0:
                ans = max(ans, min(n, left_len[i - 1] + 1))
            if i + 1 < n:
                ans = max(ans, min(n, right_len[i + 1] + 1))

            if 0 < i < n - 1:
                # Check if nums[i + 1] - nums[i - 1] is an even integer
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    d = span // 2
                    l_cnt = 1
                    if i - 2 >= 0 and nums[i - 1] - nums[i - 2] == d:
                        l_cnt = left_len[i - 1]

                    r_cnt = 1
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        r_cnt = right_len[i + 1]

                    ans = max(ans, l_cnt + 1 + r_cnt)

        return ans
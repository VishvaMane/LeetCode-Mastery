class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # inc[i]: length of non-decreasing subarray ending at i
        inc = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                inc[i] = inc[i - 1] + 1

        # dec[i]: length of non-decreasing subarray starting at i
        dec = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                dec[i] = dec[i + 1] + 1

        ans = max(inc) + (1 if max(inc) < n else 0)

        for i in range(n):
            left = inc[i - 1] if i > 0 else 0
            right = dec[i + 1] if i + 1 < n else 0

            # Replace nums[i]
            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left + 1 + right)
            else:
                ans = max(ans, left + 1, right + 1)

        return ans
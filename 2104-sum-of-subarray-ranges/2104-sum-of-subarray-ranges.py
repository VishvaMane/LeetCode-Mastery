class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_subarray_extrema(is_max: bool) -> int:
            stack = []
            total = 0
            for i in range(n + 1):
                cur = nums[i] if i < n else (float("inf") if is_max else float("-inf"))
                while stack and (
                    (nums[stack[-1]] <= cur) if is_max else (nums[stack[-1]] >= cur)
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)
            return total

        return sum_subarray_extrema(True) - sum_subarray_extrema(False)
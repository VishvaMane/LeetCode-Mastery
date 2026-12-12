class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max1 = max2 = float('-inf')
        min1 = min2 = float('inf')

        for x in nums:
            if x > max1:
                max2 = max1
                max1 = x
            elif x > max2:
                max2 = x

            if x < min1:
                min2 = min1
                min1 = x
            elif x < min2:
                min2 = x

        lim = 10**5
        cand1 = max1 * max2 * lim
        cand2 = min1 * min2 * lim
        cand3 = max1 * min1 * (-lim)

        return max(cand1, cand2, cand3)
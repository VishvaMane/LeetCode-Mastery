class Solution:
    def appealSum(self, s: str) -> int:
        last_pos = [-1] * 26
        total = 0
        curr = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            curr += i - last_pos[idx]
            total += curr
            last_pos[idx] = i

        return total
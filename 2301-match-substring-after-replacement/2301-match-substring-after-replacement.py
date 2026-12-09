class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = set()
        for old, new in mappings:
            allowed.add((old, new))

        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                a, b = sub[j], s[i + j]
                if a != b and (a, b) not in allowed:
                    match = False
                    break
            if match:
                return True

        return False
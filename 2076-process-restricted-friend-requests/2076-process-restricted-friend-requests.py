class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        comp = [1 << i for i in range(n)]
        rest = [0] * n

        for x, y in restrictions:
            rest[x] |= 1 << y
            rest[y] |= 1 << x

        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        ans = []
        for u, v in requests:
            pu, pv = find(u), find(v)
            if pu == pv:
                ans.append(True)
            elif comp[pu] & rest[pv]:
                ans.append(False)
            else:
                parent[pv] = pu
                comp[pu] |= comp[pv]
                rest[pu] |= rest[pv]
                ans.append(True)

        return ans
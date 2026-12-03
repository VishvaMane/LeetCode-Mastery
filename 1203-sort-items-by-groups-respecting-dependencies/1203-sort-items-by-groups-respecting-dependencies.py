from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_graph = [[] for _ in range(m)]
        group_indegree = [0] * m

        for curr in range(n):
            curr_g = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                prev_g = group[prev]
                if prev_g != curr_g:
                    group_graph[prev_g].append(curr_g)
                    group_indegree[curr_g] += 1

        def topo_sort(graph: list[list[int]], indegree: list[int]) -> list[int]:
            q = deque(i for i, deg in enumerate(indegree) if deg == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == len(graph) else []

        item_order = topo_sort(item_graph, item_indegree)
        if not item_order:
            return []

        group_order = topo_sort(group_graph, group_indegree)
        if not group_order:
            return []

        grouped_items = [[] for _ in range(m)]
        for item in item_order:
            grouped_items[group[item]].append(item)

        ans = []
        for g in group_order:
            ans.extend(grouped_items[g])

        return ans
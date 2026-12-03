from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]
        item_deg = [0] * n
        group_deg = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                item_graph[b].append(i)
                item_deg[i] += 1
                if group[b] != group[i]:
                    group_graph[group[b]].append(group[i])
                    group_deg[group[i]] += 1

        def topo(graph, deg):
            order = [i for i in range(len(deg)) if deg[i] == 0]
            for u in order:
                for v in graph[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        order.append(v)
            return order if len(order) == len(deg) else []

        item_order = topo(item_graph, item_deg)
        group_order = topo(group_graph, group_deg)

        if not item_order or not group_order:
            return []

        buckets = [[] for _ in range(m)]
        for i in item_order:
            buckets[group[i]].append(i)

        return [i for g in group_order for i in buckets[g]]
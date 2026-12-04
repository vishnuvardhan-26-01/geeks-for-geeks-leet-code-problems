from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        seen = set()

        for i in range(n):
            for prev in beforeItems[i]:
                g1 = group[prev]
                g2 = group[i]

                if g1 == g2:
                    # Dependency within the same group
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    # Dependency between different groups
                    if (g1, g2) not in seen:
                        seen.add((g1, g2))
                        group_graph[g1].append(g2)
                        group_indegree[g2] += 1

        def topo_sort(graph, indegree, nodes):
            q = deque(
                node for node in nodes
                if indegree[node] == 0
            )

            order = []

            while q:
                u = q.popleft()
                order.append(u)

                for v in graph[u]:
                    indegree[v] -= 1

                    if indegree[v] == 0:
                        q.append(v)

            return order

        # Topologically sort groups
        group_order = topo_sort(
            group_graph,
            group_indegree,
            range(m)
        )

        if len(group_order) != m:
            return []

        # Collect items by group
        group_items = [[] for _ in range(m)]

        for i in range(n):
            group_items[group[i]].append(i)

        # Topologically sort items within each group
        result = []

        for g in group_order:
            items = group_items[g]

            if not items:
                continue

            order = topo_sort(
                item_graph,
                item_indegree,
                items
            )

            if len(order) != len(items):
                return []

            result.extend(order)

        return result
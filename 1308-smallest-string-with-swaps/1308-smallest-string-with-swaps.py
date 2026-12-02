class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra = find(a)
            rb = find(b)

            if ra == rb:
                return

            if rank[ra] < rank[rb]:
                ra, rb = rb, ra

            parent[rb] = ra

            if rank[ra] == rank[rb]:
                rank[ra] += 1

        # Connect indices that can be swapped
        for a, b in pairs:
            union(a, b)

        # Group characters by connected component
        from collections import defaultdict
        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(s[i])

        # Sort characters in each component
        for chars in groups.values():
            chars.sort(reverse=True)

        # Build the lexicographically smallest string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        from collections import defaultdict

        mapping = defaultdict(set)

        for old, new in mappings:
            mapping[old].add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mapping[sub[j]]:
                    match = False
                    break

            if match:
                return True

        return False
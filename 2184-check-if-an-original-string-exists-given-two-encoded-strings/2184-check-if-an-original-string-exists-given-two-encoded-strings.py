from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:

        @lru_cache(None)
        def dfs(i, j, diff):
            # diff > 0: s1 has diff extra wildcard characters
            # diff < 0: s2 has -diff extra wildcard characters
            if i == len(s1) and j == len(s2):
                return diff == 0

            # Parse numbers from s1
            if i < len(s1) and s1[i].isdigit():
                num = 0
                while i < len(s1) and s1[i].isdigit():
                    num = num * 10 + int(s1[i])
                    i += 1
                    if dfs(i, j, diff + num):
                        return True
                return False

            # Parse numbers from s2
            if j < len(s2) and s2[j].isdigit():
                num = 0
                while j < len(s2) and s2[j].isdigit():
                    num = num * 10 + int(s2[j])
                    j += 1
                    if dfs(i, j, diff - num):
                        return True
                return False

            # Match characters when no wildcard difference exists
            if diff == 0:
                if i < len(s1) and j < len(s2):
                    if s1[i] == s2[j]:
                        return dfs(i + 1, j + 1, 0)

            # Consume a character from s1
            if diff < 0 and i < len(s1):
                return dfs(i + 1, j, diff + 1)

            # Consume a character from s2
            if diff > 0 and j < len(s2):
                return dfs(i, j + 1, diff - 1)

            return False

        return dfs(0, 0, 0)
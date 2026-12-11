class Solution:
    def canMakeSubsequence(self, s, t):
        n, m = len(s), len(t)

        if n > m:
            return False

        # left[i] = position in t where s[:i] finishes
        left = [-1] * (n + 1)
        j = 0

        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                break

            left[i + 1] = j
            j += 1

        # right[i] = position in t where s[i:] starts
        right = [-1] * (n + 1)
        right[n] = m
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        # Try replacing each character
        for i in range(n):
            if left[i] != -1 or i == 0:
                if right[i + 1] != -1:
                    if left[i] + 1 < right[i + 1]:
                        return True

        return False
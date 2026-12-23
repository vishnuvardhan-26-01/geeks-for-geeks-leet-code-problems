class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        total = 0
        current = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')

            current += i - last[idx]
            total += current

            last[idx] = i

        return total
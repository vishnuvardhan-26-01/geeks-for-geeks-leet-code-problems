class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)

        # Calculate adjacent differences
        d = [0] * n

        for i in range(1, n):
            d[i] = nums[i] - nums[i - 1]

        # f[i] = longest arithmetic subarray ending at i
        # g[i] = longest arithmetic subarray starting at i
        f = [2] * n
        g = [2] * n

        f[0] = 1
        g[n - 1] = 1

        # Calculate prefix lengths
        for i in range(2, n):
            if d[i] == d[i - 1]:
                f[i] = f[i - 1] + 1

        # Calculate suffix lengths
        for i in range(n - 3, -1, -1):
            if d[i + 1] == d[i + 2]:
                g[i] = g[i + 1] + 1

        ans = 3

        # Try replacing every index
        for i in range(n):
            ans = max(ans, f[i], g[i])

            # Extend the arithmetic subarray from the left
            if i > 0:
                ans = max(ans, f[i - 1] + 1)

            # Extend the arithmetic subarray from the right
            if i + 1 < n:
                ans = max(ans, g[i + 1] + 1)

            # Try connecting left and right sides
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]

                if diff % 2 == 0:
                    diff //= 2

                    length = 3

                    if i > 1 and diff == d[i - 1]:
                        length += f[i - 1] - 1

                    if i < n - 2 and diff == d[i + 2]:
                        length += g[i + 1] - 1

                    ans = max(ans, length)

        return min(n, ans)
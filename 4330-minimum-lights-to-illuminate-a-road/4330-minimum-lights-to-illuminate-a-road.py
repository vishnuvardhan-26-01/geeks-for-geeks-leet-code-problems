class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Calculate coverage from existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        active = 0
        additional_until = -1

        for i in range(n):
            active += diff[i]

            # Already illuminated
            if active > 0 or i <= additional_until:
                continue

            # Install a bulb as far right as possible
            pos = min(i + 1, n - 1)
            additional_until = min(n - 1, pos + 1)
            ans += 1

        return ans
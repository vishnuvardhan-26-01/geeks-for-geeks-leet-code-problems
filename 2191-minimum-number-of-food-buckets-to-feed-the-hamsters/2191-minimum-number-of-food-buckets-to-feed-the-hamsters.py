class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        fed = [False] * n

        for i in range(n):
            if hamsters[i] == 'H':
                if fed[i]:
                    continue

                # Place bucket on the right
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    fed[i] = True

                    if i + 2 < n and hamsters[i + 2] == 'H':
                        fed[i + 2] = True

                # Otherwise, try placing bucket on the left
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    fed[i] = True

                else:
                    return -1

        return buckets
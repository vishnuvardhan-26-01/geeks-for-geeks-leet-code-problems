class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        states = set()

        for mask in range(16):
            count = bin(mask).count('1')

            if count > presses or (presses - count) % 2 != 0:
                continue

            bulbs = []

            for i in range(1, min(n, 6) + 1):
                on = 1

                if mask & 1:       # Button 1: all bulbs
                    on ^= 1

                if mask & 2 and i % 2 == 0:  # Button 2: even
                    on ^= 1

                if mask & 4 and i % 2 == 1:  # Button 3: odd
                    on ^= 1

                if mask & 8 and (i - 1) % 3 == 0:  # Button 4
                    on ^= 1

                bulbs.append(on)

            states.add(tuple(bulbs))

        return len(states)
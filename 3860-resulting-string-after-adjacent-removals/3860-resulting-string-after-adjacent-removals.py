class Solution:
    def resultingString(self, s):
        stack = []

        for ch in s:
            if stack:
                a = ord(stack[-1]) - ord('a')
                b = ord(ch) - ord('a')

                if (a - b) % 26 in (1, 25):
                    stack.pop()
                    continue

            stack.append(ch)

        return ''.join(stack)
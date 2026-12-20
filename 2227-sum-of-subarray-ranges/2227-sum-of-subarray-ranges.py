class Solution:
    def subArrayRanges(self, nums):
        n = len(nums)

        def sumSubarrayMax():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (
                    i == n or nums[stack[-1]] < nums[i]
                ):
                    mid = stack.pop()

                    left = stack[-1] if stack else -1
                    right = i

                    count = (mid - left) * (right - mid)
                    total += nums[mid] * count

                stack.append(i)

            return total

        def sumSubarrayMin():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (
                    i == n or nums[stack[-1]] > nums[i]
                ):
                    mid = stack.pop()

                    left = stack[-1] if stack else -1
                    right = i

                    count = (mid - left) * (right - mid)
                    total += nums[mid] * count

                stack.append(i)

            return total

        return sumSubarrayMax() - sumSubarrayMin()
class Solution:
    def longestSubarray(self, nums):
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Longest non-decreasing subarray ending at each index
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Longest non-decreasing subarray starting at each index
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        # Try replacing each element
        for i in range(n):
            l = left[i - 1] if i > 0 else 0
            r = right[i + 1] if i < n - 1 else 0

            # Replace nums[i] and extend towards the left or right
            ans = max(ans, l + 1, r + 1)

            # Can we connect both sides?
            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, l + 1 + r)

        return ans
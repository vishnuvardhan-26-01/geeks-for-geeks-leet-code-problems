class Solution:
    def arrayChange(self, nums, operations):
        position = {}

        # Store each number's index
        for i, num in enumerate(nums):
            position[num] = i

        # Apply operations
        for old, new in operations:
            idx = position[old]

            nums[idx] = new

            del position[old]
            position[new] = idx

        return nums
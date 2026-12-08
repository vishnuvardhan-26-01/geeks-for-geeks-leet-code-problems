
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:

        total_sum = sum(nums)

        left_sum = 0
        min_difference = float('inf')
        answer = 0

        n = len(nums)

        for i in range(n):

            left_sum += nums[i]

            right_sum = total_sum - left_sum

            left_avg = left_sum // (i + 1)

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = right_sum // (n - i - 1)

            difference = abs(left_avg - right_avg)

            if difference < min_difference:
                min_difference = difference
                answer = i

        return answer

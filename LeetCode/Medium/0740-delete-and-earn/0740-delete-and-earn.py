class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        if not nums:
            return 0

        max_val = max(nums)
        points = [0] * (max_val + 1)
        for num in nums:
            points[num] += num

        prev2 = 0
        prev1 = points[1]

        for v in range(2, max_val + 1):
            curr = max(prev1, prev2 + points[v])
            prev2 = prev1
            prev1 = curr

        return prev1
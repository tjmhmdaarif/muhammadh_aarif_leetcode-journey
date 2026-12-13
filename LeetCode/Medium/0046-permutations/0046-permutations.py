class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res: list[list[int]] = []
        n = len(nums)


        def backtrack (idx : int) -> None:
            if idx == n:
                res.append(nums[:])
                return

            for i in range(idx, n):
                nums[idx], nums[i] = nums[i], nums[idx]
                backtrack(idx  + 1)
                nums[idx], nums[i] = nums[i], nums[idx]

        backtrack(0)
        return res
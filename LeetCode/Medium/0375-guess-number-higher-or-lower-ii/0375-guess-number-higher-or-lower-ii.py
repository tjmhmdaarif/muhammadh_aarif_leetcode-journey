class Solution:
    def getMoneyAmount(self, n: int) -> int:
        dp = [[0] * (n + 2) for _ in range(n + 2)]

        for length in range(2, n + 1):
            for l in range(1, n - length + 2):
                r = l + length - 1
                best = float("inf")
                for x in range(l, r + 1):
                    worst_branch = max(dp[l][x - 1], dp[x + 1][r])
                    best = min(best, x + worst_branch)
                dp[l][r] = best


        return dp[1][n]
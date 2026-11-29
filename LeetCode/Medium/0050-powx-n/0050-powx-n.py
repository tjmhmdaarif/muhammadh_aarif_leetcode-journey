class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0

        neg = n < 0
        exp = -n if neg else n

        ans = 1.0
        base = x

        while exp > 0:
            if exp & 1:
                ans *= base
            base *= base
            exp >>= 1

        return 1.0 / ans if neg else ans
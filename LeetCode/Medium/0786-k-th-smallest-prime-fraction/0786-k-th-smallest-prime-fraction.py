class Solution:
    def kthSmallestPrimeFraction(self, arr: list[int], k: int) -> list[int]:
        n = len(arr)
        lo, hi = 0.0, 1.0
        ans = [0, 1]

        for _ in range(100):
            mid = (lo + hi) / 2.0
            count = 0
            best_num, best_den = 0, 1
            i = 0

            for j in range(1,n):
                while i < j and arr[i] <= mid * arr[j]:
                    i += 1
                count += i

                if i > 0 and arr[i - 1] * best_den > best_num * arr[j]:
                    best_num, best_den = arr[i - 1], arr[j]
            if count >= k:
                ans = [best_num, best_den]
                hi = mid
            else:
                lo = mid

        return ans
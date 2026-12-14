class Solution:
    def findRadius(self, houses: list[int], heaters: list[int]) -> int:
        houses.sort()
        heaters.sort()
        ans = 0

        for h in houses:
            idx = bisect.bisect_left(heaters, h)

            right_dist = heaters[idx] - h if idx < len(heaters) else float("inf")

            left_dist = h - heaters[idx - 1] if idx > 0 else float("inf")

            closest = min(left_dist, right_dist)
            ans = max(ans, closest)
        return ans
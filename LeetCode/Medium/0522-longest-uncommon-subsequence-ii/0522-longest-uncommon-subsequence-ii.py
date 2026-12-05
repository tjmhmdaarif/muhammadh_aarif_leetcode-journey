class Solution:
    def findLUSlength(self, strs: list[str]) -> int:
        def is_subsequence(sub: str, full: str) -> bool:
            it = iter(full)
            return all(ch in it for ch in sub)

        strs.sort(key=len, reverse=True)

        for i, candidate in enumerate(strs):
            is_uncommon = True
            for j, other in enumerate(strs):
                if i == j:
                    continue

                if len(other) < len(candidate):
                    break
                if is_subsequence(candidate, other):
                    is_uncommon = False
                    break

            if is_uncommon:
                return len(candidate)

        return -1
        
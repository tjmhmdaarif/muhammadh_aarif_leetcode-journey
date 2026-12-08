class Solution:
    def longestStrChain(self, words: list[str]) -> int:
        words.sort(key=len)
        dp: dict[str, int] = {}
        best = 1

        for word in words:
            chain_len = 1
            for i in range(len(word)):
                prev = word[:i] + word[i + 1 :]
                if prev in dp:
                    chain_len = max(chain_len, dp[prev] + 1)
            dp[word] = chain_len
            if chain_len > best:
                best = chain_len

        return best
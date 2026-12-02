class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:

        banned_set = set(banned)
        words = re.findall(r"[a-z]+", paragraph.lower())
        counts = Counter(word for word in words if  word not in banned_set)
        return max(counts, key=counts.get)
        
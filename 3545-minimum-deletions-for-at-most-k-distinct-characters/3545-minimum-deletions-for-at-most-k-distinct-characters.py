class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        distinct = len(freq)

        if distinct <= k:
            return 0

        counts = sorted(freq.values())

        return sum(counts[:distinct - k])

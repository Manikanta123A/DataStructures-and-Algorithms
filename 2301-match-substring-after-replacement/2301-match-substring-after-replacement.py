class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        
        hasher = {}

        for old, new in mappings:
            if old not in hasher:
                hasher[old] = set()
            hasher[old].add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            valid = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if sub[j] not in hasher or s[i + j] not in hasher[sub[j]]:
                    valid = False
                    break

            if valid:
                return True

        return False

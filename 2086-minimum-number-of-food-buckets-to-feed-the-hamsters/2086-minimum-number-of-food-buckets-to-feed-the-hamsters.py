class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        n = len(hamsters)
        ans = 0

        for i in range(n):

            if hamsters[i] == '.' or hamsters[i] == 'B':
                continue

            if i > 0 and hamsters[i - 1] == 'B':
                continue

            if i + 1 < n and hamsters[i + 1] == '.':
                hamsters[i + 1] = 'B'
                ans += 1

            elif i > 0 and hamsters[i - 1] == '.':
                hamsters[i - 1] = 'B'
                ans += 1

            else:
                return -1

        return ans

    
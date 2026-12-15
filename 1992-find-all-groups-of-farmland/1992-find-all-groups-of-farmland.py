class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:

        m, n = len(land), len(land[0])
        ans = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 0:
                    continue

                if i > 0 and land[i-1][j] == 1:
                    continue

                if j > 0 and land[i][j-1] == 1:
                    continue

                r, c = i, j

                while r < m-1 and land[r+1][j] == 1:
                    r += 1

                while c < n-1 and land[i][c+1] == 1:
                    c += 1

                ans.append([i, j, r, c])

        return ans

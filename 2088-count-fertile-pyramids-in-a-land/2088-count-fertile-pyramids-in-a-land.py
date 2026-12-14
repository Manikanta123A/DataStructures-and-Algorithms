class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid) 
        n = len(grid[0])

        res = 0 
        dp = deepcopy(grid)

        for i in range(m-2, -1,-1):
            for j in range(1, n-1):
                if grid[i][j] == 1:
                    dp[i][j] = min( dp[i+1][j], dp[i+1][j-1],dp[i+1][j+1]) + 1
                    res += dp[i][j] -1 
        dp2 = deepcopy(grid)
        for i in range(1,m):
            for j in range(1, n-1):
                if grid[i][j] == 1:
                    dp2[i][j] =  min( dp2[i-1][j], dp2[i-1][j-1],dp2[i-1][j+1]) + 1
                    res += dp2[i][j] -1 
        return res
        
class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m,n = len(grid),len(grid[0])
        tr, tc = target

        dirs = [
            (-1,0,1),
            (1,0, 4),
            (0,-1,8),
            (0,1,2)
        ]
        q = deque() 
        steps = [[-1]*n for i in range(m)]
        for r in range(m):
            for c in range(n):
                for (dr,dc,bit) in dirs:
                    nr, nc = r+dr, c+dc
                    if not( 0<= nr<m and 0<=nc <n):
                        if grid[r][c] & bit:
                            if steps[r][c] == -1:
                                steps[r][c] = 1
                                q.append((r,c))
        

        #BFS
        while q:
            r,c = q.popleft() 

            if r == tr and c == tc:
                return steps[r][c]
            for dr,dc,bit in dirs:
                nr,nc = r + dr, c+dc 
                if 0<=nr<m and 0<=nc<n:
                    if ( grid[r][c] & bit and steps[nr][nc] == -1 ):
                        steps[nr][nc]  = steps[r][c] + 1
                        q.append((nr,nc))
        return -1



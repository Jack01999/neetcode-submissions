from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # BFS level order
        # Start queue with all oranges that are rotten (2)
        # if len(visited) != total fruits, return -1
        res = 0
        numFruits = 0
        visited = set()
        ROWS, COLS = len(grid), len(grid[0])
        queue = deque([])
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r,c))
                    numFruits += 1
                    visited.add((r,c))
                elif grid[r][c] == 1:
                    numFruits += 1
        
        while queue:
            print(queue)
            size = len(queue)
            for i in range(size):
                currR,currC = queue.popleft()
                for x,y in [(0,1),(1,0),(-1,0),(0,-1)]:
                    newR,newC = currR+x, currC+y
                    if newR < 0 or newC < 0 or newR >= ROWS or newC >= COLS or (newR,newC) in visited or grid[newR][newC] == 0 or grid[newR][newC] == 2:
                        continue
                    visited.add((newR,newC))
                    queue.append((newR,newC))
            if queue:
                res += 1
        if len(visited) != numFruits:
            return -1
        return res


        
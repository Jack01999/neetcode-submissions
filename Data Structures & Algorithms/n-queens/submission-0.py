class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        colSet = set()
        posDiag = set()
        negDiag = set()
        res = []
        board = [['.' for i in range(n)] for j in range(n)]

        def isValid(r: int, c: int) -> bool:
            if c in colSet or (r-c) in negDiag or (r+c) in posDiag:
                return False
            return True

        def backtrack(r: int) -> bool:
            if r == n:
                copyBoard = ["".join(row) for row in board]
                res.append(copyBoard)
                return
            
            for c in range(n):
                if not isValid(r,c):
                    continue
                board[r][c] = 'Q'
                colSet.add(c)
                posDiag.add((r+c))
                negDiag.add((r-c))
                backtrack(r+1)
                board[r][c] = '.'
                colSet.remove(c)
                posDiag.remove((r+c))
                negDiag.remove((r-c))
        
        backtrack(0)
        return res
        
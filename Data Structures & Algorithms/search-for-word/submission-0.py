class Solution:

    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS,COLS = len(board), len(board[0])
        firstChar = word[0]
        path = set()
        def dfs(row: int, col: int, index: int) -> bool:
            if index == len(word):
                return True
            if row < 0 or col < 0 or row >= ROWS or col >= COLS or (row,col) in path or board[row][col] != word[index]:
                return False

            # Pre-recurse, add current cell to path
            path.add((row,col))
            # recurse
            res = (dfs(row+1,col,index+1) or dfs(row,col+1,index+1) or dfs(row-1,col,index+1) or dfs(row,col-1,index+1))
            # Post-recurse
            path.remove((row,col))
            return res

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == firstChar:
                    if dfs(r,c,0):
                        return True
        return False

        
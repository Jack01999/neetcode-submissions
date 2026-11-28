class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        ROWS,COLS = len(word2)+1, len(word1)+1
        # Inf because we need min
        matrix = [[float('inf') for c in range(COLS)] for r in range(ROWS)]
        # Recurrence = min(1+[i-1][j-1], 1+[i-1][j], 1+[i][j-1])
        # Initialize row 0 and col 0
        for i in range(COLS):
            matrix[0][i] = i
        for i in range(ROWS):
            matrix[i][0] = i
        for r in range(1, ROWS):
            for c in range(1, COLS):
                if word2[r-1] == word1[c-1]:
                    matrix[r][c] = matrix[r-1][c-1]
                else:
                    matrix[r][c] = min(1+matrix[r-1][c-1],1+matrix[r-1][c],1+matrix[r][c-1])
        print(matrix)
        return matrix[ROWS-1][COLS-1]


        
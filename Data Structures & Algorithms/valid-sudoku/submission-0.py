class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows, cols = len(board), len(board[0])

        
        for r in range(rows):
            row = set()
            for c in range(cols):
                if board[r][c] == '.': continue
                if board[r][c] in row: return False
                row.add(board[r][c])
        
        for c in range(cols):
            col = set()
            for r in range(rows):
                if board[r][c] == '.': continue
                if board[r][c] in col: return False
                col.add(board[r][c])

        for r in range(0, rows, 3):
            for c in range(0, cols, 3):
                if not self.isValidSquare(r, c, board): return False
        
        return True
    def isValidSquare(self, row: int, col: int, board):
        square = set()
        for r in range(row, row + 3):
            for c in range(col, col + 3):
                if board[r][c] == '.': continue
                if board[r][c] in square: return False
                square.add(board[r][c])
        return True

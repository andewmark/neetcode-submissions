class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        dupNums = set()

        # Rows
        for nums in board:
            for n in nums:
                if n == ".":
                    continue
                if n in dupNums:
                    return False
                else:
                    dupNums.add(n)
            dupNums.clear()
        dupNums.clear()

        # Cols
        for col in range(9):
            for i in range(9):
                if board[i][col] == ".":
                    continue
                if board[i][col] in dupNums:
                    return False
                dupNums.add(board[i][col])
            dupNums.clear()
        
        # Squares
        for square in range(9):
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = (square//3) * 3 + i
                    col = (square%3) * 3 + j
                    if board[row][col] == ".":
                        continue
                    if board[row][col] in dupNums:
                        return False
                    dupNums.add(board[row][col])
            dupNums.clear()

        return True
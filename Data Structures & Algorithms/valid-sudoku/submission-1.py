class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = defaultdict(dict)
        col = defaultdict(dict)
        box = defaultdict(dict)

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == '.':
                    continue
                k = (i // 3 * 3) + (j // 3)
                if board[i][j] in row[i]:
                    return False
                if board[i][j] in col[j]:
                    return False
                if board[i][j] in box[k]:
                    return False
                row[i][board[i][j]] = True
                col[j][board[i][j]] = True
                box[k][board[i][j]] = True
        return True
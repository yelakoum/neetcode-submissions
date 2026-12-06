from collections import Counter
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def is_valid(unit):
            nums = [c for c in unit if c != '.']
            return len(nums) == len(set(nums))

        # 1. Vérifier les lignes
        for row in board:
            if not is_valid(row):
                return False

        # 2. Vérifier les colonnes
        for col in zip(*board):
            if not is_valid(col):
                return False

        # 3. Vérifier les carrés 3x3
        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                box = [board[i][j] for i in range(r, r + 3) for j in range(c, c + 3)]
                if not is_valid(box):
                    return False

        return True
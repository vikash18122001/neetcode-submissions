class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        box_3_3 = [set() for i in range(9)]
        for i in range(9):
            col_set = set()
            row_set = set()
            for j in range(9):
                val = board[i][j]
                val_2 = board[j][i]
                if val != ".":
                    if val in col_set:
                        return False
                    col_set.add(val)
                if val_2 != ".":
                    if val_2 in row_set:
                        return False
                    row_set.add(val_2)

                box_index = (i // 3) * 3 + (j // 3)
                if val in box_3_3[box_index]:
                    return False
                if val!=".":
                    box_3_3[box_index].add(val)
        return True
                


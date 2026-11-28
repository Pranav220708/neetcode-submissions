from collections import defaultdict


class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        # Track seen digits separately for each row, column, and 3x3 sub-box
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)  # Keyed by (row // 3, col // 3) from (0,0) to (2,2)

        # Scan every cell on the fixed 9x9 board
        for r in range(9):
            for c in range(9):
                val = board[r][c]

                # Ignore empty cells; validity only checks currently filled digits
                if val == ".":
                    continue

                box_key = (r // 3, c // 3)

                # If the digit already appears in this row, column, or 3x3 box, the board is invalid
                if (
                    val in rows[r]
                    or val in cols[c]
                    or val in boxes[box_key]
                ):
                    return False

                # Record the digit as seen in its row, column, and 3x3 box
                rows[r].add(val)
                cols[c].add(val)
                boxes[box_key].add(val)

        # No rule violations found across the entire board
        return True
        
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)

        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(n):
            for c in range(n):
                val = board[r][c]
                if val == ".":
                    continue

                if (val in rows[r]) or (val in cols[c]) or (val in squares[(r // 3, c // 3)]):
                    return False
                    
                cols[c].add(val)
                rows[r].add(val)
                squares[(r // 3, c // 3)].add(val)

        return True
import collections

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = collections.defaultdict(set)
        cols = collections.defaultdict(set)
        subboxes = collections.defaultdict(set)

        # time is O(n^2)
        for r in range(9):
            for c in range(9):
                # skip the empty .
                if board[r][c] == ".":
                    continue
                
                # some condition is a duplicate
                if board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in subboxes[r // 3, c // 3]:
                    return False
                
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                subboxes[r // 3, c // 3].add(board[r][c])
        
        return True




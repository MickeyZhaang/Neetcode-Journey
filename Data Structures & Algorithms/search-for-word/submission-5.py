class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(row, col, ptr):
            if ptr >= len(word) or board[row][col] != word[ptr]:
                return False
            next_char_ptr = ptr + 1
            return (
                dfs(row + 1, col, next_char_ptr) if row + 1 < len(board) else True or
                dfs(row - 1, col, next_char_ptr) if row - 1 >= 0 else True or
                dfs(row, col + 1, next_char_ptr) if col + 1 < len(board[row]) else True or
                dfs(row, col - 1, next_char_ptr) if col - 1 >= 0 else True
            )
            
        
        for r in range(len(board)):
            for c in range(len(board[r])):
                if dfs(r,c,0):
                    return True
        return False
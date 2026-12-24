class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(row, col, ptr):
            if (row, col) in visited:
                visited.remove((row, col))
                return False
            if ptr >= len(word) or board[row][col] != word[ptr]:
                return False
            if ptr == len(word) - 1 and board[row][col] == word[ptr]:
                return True
            
            visited.add((row, col))
            next_ptr = ptr + 1
            return (
                (row + 1 < len(board) and dfs(row + 1, col, next_ptr)) or
                (row - 1 >= 0 and dfs(row - 1, col, next_ptr)) or
                (col + 1 < len(board[row]) and dfs(row, col + 1, next_ptr)) or
                (col - 1 >= 0 and dfs(row, col - 1, next_ptr))
            )
            
        for r in range(len(board)):
            for c in range(len(board[r])):
                visited = set()
                if dfs(r, c, 0):
                    return True
        return False
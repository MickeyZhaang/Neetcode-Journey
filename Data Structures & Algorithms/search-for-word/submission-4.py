class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(row, col):
            visited = set()
            stack = [(row, col)]
            ptr = 0
            while stack and ptr < len(word):
                r, c = stack.pop()
                if board[r][c] != word[ptr]:
                    if (r, c) in visited:
                        ptr -= 1
                        visited.remove((r, c))
                    continue
                visited.add((r, c))
                ptr += 1
                if ptr == len(word):
                    return True
                if r + 1 < len(board) and board[r+1][c] == word[ptr]:
                    stack.append((r + 1, c))
                if r - 1 >= 0 and board[r-1][c] == word[ptr]:
                    stack.append((r -1, c))
                if c + 1 < len(board[r]) and board[r][c + 1] == word[ptr]:
                    stack.append((r, c + 1))
                if c - 1 >= 0 and board[r][c - 1] == word[ptr]:
                    stack.append((r, c - 1))
            return False
        
        for r in range(len(board)):
            for c in range(len(board[r])):
                if dfs(r,c):
                    return True
        return False
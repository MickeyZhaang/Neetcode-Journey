class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(row, col):
            visited = set()
            stack = [(row, col)]
            ptr = 0
            while stack and ptr < len(word):
                r, c = stack.pop()
                if board[r][c] != word[ptr] or (r, c) in visited:
                    continue
                visited.add((r, c))
                ptr += 1
                stack.append((r + 1, c)) if r + 1 < len(board) else None
                stack.append((r - 1, c)) if r - 1 >= 0 else None
                stack.append((r, c + 1)) if c + 1 < len(board[r]) else None
                stack.append((r, c - 1)) if c - 1 >= 0 else None
            return len(word) == ptr
        
        for r in range(len(board)):
            for c in range(len(board[r])):
                if dfs(r,c):
                    return True
        return False
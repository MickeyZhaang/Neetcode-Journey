class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(row, col):
            is_island = (row, col) not in visited and grid[row][col] == '1'
                
            stack = [(row, col)]
            while stack:
                r, c = stack.pop()
                if (r,c) in visited or grid[r][c] == "0":
                    continue
                visited.add((r, c))
                stack.append((r + 1, c)) if r + 1 < len(grid) else None
                stack.append((r - 1, c)) if r - 1 >= 0 else None
                stack.append((r, c + 1)) if c + 1 < len(grid[r]) else None
                stack.append((r, c - 1)) if c - 1 >= 0 else None
            return is_island

        visited = set()
        num_islands = 0
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if dfs(r, c):
                    num_islands += 1
        return num_islands




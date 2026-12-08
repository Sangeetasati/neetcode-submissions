class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        found_word = set()
        def backtrack(row, col, idx):
            if idx == len(word):
                return True

            if (
                row<0 or col<0 or
                row >= rows or col >= cols or 
                board[row][col] != word[idx] or
                (row,col) in found_word
                ):
                return False
            
            found_word.add((row, col))
            res = (
                backtrack(row+1, col, idx+1) or 
                backtrack(row-1, col, idx+1) or
                backtrack(row, col+1, idx+1) or
                backtrack(row, col-1, idx+1)
                )
            found_word.remove((row, col))
            return res
            

        for i in range(rows):
            for j in range(cols):
                if backtrack(i,j,0):
                    return True
        return False


            

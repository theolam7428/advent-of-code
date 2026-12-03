def solution(grid:[[str]])->int:
    ROWS, COLS = len(grid), len(grid[0])
    res = 0
    directions = [
        (-1,-1),
        (-1,0),
        (-1,1),
        (0,-1),
        (0,1),
        (1,-1),
        (1,0),
        (1,1)
    ]
    
    def countRolls(r,c) ->int:
        rolls = 0
        for dr,dc in directions:
            nr,nc = r+dr, c+dc
            if 0<=nr<ROWS and 0 <= nc < COLS:
                value = grid[nr][nc]
                if value == "@":
                    rolls += 1
        return rolls 
    
    
    for r in range(ROWS):
        for c in range(COLS):
            adjacentRolls = countRolls(r,c)
            if grid[r][c] == "@" and adjacentRolls < 4:
                res += 1    
            
    return res

with open("input.txt","r") as file:
    grid = []
    for line in file:
        row = list(line.strip())
        grid.append(row)
    print(solution(grid))
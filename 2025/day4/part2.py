from collections import deque
import time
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
    
    accessible = True
    while accessible:
        prev = res
        
        for r in range(ROWS):
            for c in range(COLS):
                adjacentRolls = countRolls(r,c)
                if grid[r][c] == "@" and adjacentRolls < 4:
                    res += 1    
                    grid[r][c] = "."
        if prev == res:
            break
            
    return res

def optimalSolution(grid:[[str]])->int:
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
    #Counts map
    counts = [[0]*COLS for _ in range(ROWS)]
    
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
            counts[r][c] = countRolls(r,c)
    
    queue = deque()
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == "@" and counts[r][c] < 4:
                queue.append((r,c))
    
    while queue:
        r,c = queue.popleft()
        if grid[r][c] != "@":
            continue
        #Mark change
        grid[r][c] = '.'
        res += 1    
        
        #Update neighbour count
        for dr,dc in directions:
            nr,nc = r+dr, c+dc
            if 0<=nr<ROWS and 0 <= nc < COLS:
                if grid[nr][nc] == "@":
                    counts[nr][nc] -=1
                    if counts[nr][nc] == 3:
                        queue.append((nr,nc))
    return res
            
    

with open("input.txt","r") as file:
    grid = []
    for line in file:
        row = list(line.strip())
        grid.append(row)
        
    # start = time.perf_counter()
    # print(solution(grid))
    # end = time.perf_counter()
    # print(f"Solution: {end-start:.6f}")
    
    # start = time.perf_counter()
    # print(optimalSolution(grid))
    # end = time.perf_counter()
    # print(f"Optimal Solution: {end-start:.6f}")
    print(optimalSolution(grid))
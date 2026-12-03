def solution(forest:[[str]])->int:
    ROWS,COLS = len(forest), len(forest[0])
    res = 0
    for r in range(ROWS):
        for c in range(COLS):
            maxWidth = min(ROWS-r-1, COLS-c-1)
            for distance in range(1,maxWidth+1):
                if forest[r][c] == "#" and forest[r+distance][c] == "#"  and forest[r][c+distance] == "#" and forest[r+distance][c+distance] == "#":
                    res += 1
    return res
   

with open("input.txt","r") as file:
    forest = []
    for line in file:
        row = list(line.strip())
        forest.append(row)
    print(solution(forest))
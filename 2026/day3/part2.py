from typing import List

def solution(coordinates:List) -> int:
    squares = set()
    for i in range(len(coordinates)):
        for j in range(i+1, len(coordinates)):
            A, B = coordinates[i], coordinates[j]
            dx,dy = B[0]-A[0], B[1]-A[1]
            # Rotate 90 clockwise
            C = (A[0]-dy,A[1]+dx)
            D = (B[0]-dy,B[1]+dx)
            if C in coordinates and D in coordinates:
                square = tuple(sorted([A,B,C,D]))
                squares.add(square)
            
            #Rotate -90 counter-clockwise
            C = (A[0]+dy,A[1]-dx)
            D = (B[0]+dy,B[1]-dx)
            if C in coordinates and D in coordinates:
                square = tuple(sorted([A,B,C,D]))
                squares.add(square)

    return len(squares)
            

with open("input.txt",'r') as file:
    coordinates = set()
    for r, row in enumerate(file.readlines()):
        for c, ch in enumerate(row):
            if ch == "#":
                coordinates.add((r,c))
    print(solution(list(coordinates)))
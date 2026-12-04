def solution(manifold:[str]):
    beams = set()
    beams.add(manifold[0].index("S"))
    count = 0
    for row in manifold:
        for i in range(len(row)):
            if row[i] == "^" and i in beams:
                beams.remove(i)
                count+=1
                beams.add(i+1)
                beams.add(i-1)
    return count

with open("input.txt","r") as file:
    manifold = []
    for line in file:
        manifold.append(line.strip())
    print(solution(manifold))
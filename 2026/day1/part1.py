

def solution(ids:[str])->int:
    countMap = {}
    result = 1
    for id in ids:
        countMap[id] = countMap.get(id,0) + 1
    top3 = list(map(int,dict(sorted(countMap.items(), key=lambda item:item[1],reverse=True)[:3]).keys()))
    for v in top3:
        result *= v
    return result 
    

if __name__ == "__main__":
    inputs = []
    with open("2026/input1.txt","r") as f:
        for line in f:
            inputs.append(line.strip())
    print(solution(inputs))
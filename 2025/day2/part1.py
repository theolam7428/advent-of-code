
def isInvalidId(s:str, min_len= 0) -> bool:
    n = len(s)
    if len(s) %2 != 0:
        return False
    mid = len(s) // 2
    return s[:mid] == s[mid:]


def solution(ranges:any):
    invalidIds =  []

    for r in ranges:
       left, right = r.split("-")
       for num in range(int(left), int(right) + 1):
           numStr = str(num)
           if isInvalidId(numStr):
               invalidIds.append(num)
    return sum(invalidIds)
    

if __name__== "__main__":
    inputs = []
    with open("input.txt","r") as f:
        for line in f:
            inputs = list(line.strip().split(","))
    print(solution(inputs))

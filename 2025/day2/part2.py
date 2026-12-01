
def isInvalidId(s:str) -> bool:
    window_size = 1
    while window_size <= len(s) // 2:
        if len(s) % window_size == 0:
            first = s[:window_size]
            matched = True
            for i in range(window_size, len(s),window_size):
                if s[i:i+window_size] != first:
                    matched = False
                    break
            if matched:
                return True
        window_size += 1
    return False
   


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

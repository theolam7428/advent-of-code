
def solution(batteries:any):
  
    joltage = []
    for battery in batteries:
        curr = ''
        l = 0
        n = len(battery)
        k=12
        for i in range(k):
            r = n - k+i
            maxIndex = l
            for j in range(l,r+1):
                if ord(battery[j]) > ord(battery[maxIndex]):
                    maxIndex = j
            curr += battery[maxIndex]
            l = maxIndex + 1
        joltage.append(int(curr))
    return sum(joltage)




if __name__== "__main__":
    inputs = []
    with open("input.txt","r") as f:
        for line in f:
            inputs.append(line.strip())
    print(solution(inputs))
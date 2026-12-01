
def solution(batteries:any):
  
    joltage = []
    for battery in batteries:
        l = 0
        for i in range(len(str(battery))-1):
           if ord(battery[i]) > ord(battery[l]):
               l = i
        r = l + 1
        for j in range(l+1, len(str(battery))):
            if ord(battery[j]) > ord(battery[r]):
               r = j
        joltage.append(int(battery[l]+battery[r]))
    return sum(joltage)            


if __name__== "__main__":
    inputs = []
    with open("input.txt","r") as f:
        for line in f:
            inputs.append(line.strip())
    print(solution(inputs))
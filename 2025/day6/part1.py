import math
def solution(worksheet:[[]]):
    total = 0
  
    for i in range(len(worksheet[0])):
        col = [row[i] for row in worksheet[:-1]]
       
        operator = worksheet[-1][i]
        if operator == "+":
            total += sum(col)
        if operator == "*":
            total += math.prod(col)
    return total



if __name__=="__main__":
    worksheet =[]
    with open("input.txt","r") as f:
        for line in f:
            row = line.strip().split()
            if row[0].isdigit():
                row = list(map(int,row))
            
            worksheet.append(row)
    print(solution(worksheet))

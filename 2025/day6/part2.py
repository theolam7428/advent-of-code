import math
def solution(worksheet):
    maxWidth = -1
    for row in worksheet:
        maxWidth = max(maxWidth, len(row))
    for row in worksheet:
        if len(row) < maxWidth:
            row = row+" "*(maxWidth-len(row))
    ROWS, COLS = len(worksheet), maxWidth
    res = 0
    currentNumbers = []
    for c in range(COLS-1,-1,-1):
        number = ""
        operator=""
        for r in range(ROWS):
            if worksheet[r][c].isdigit():
                number +=worksheet[r][c]
            elif worksheet[r][c] == "+" or worksheet[r][c] == "*":
                operator = worksheet[r][c]
        if number != "":
            currentNumbers.append(int(number))
        if operator != "":
            if operator == "+":
                res += sum(currentNumbers)
            elif operator == "*":
                res += math.prod(currentNumbers)
            currentNumbers = []
            operator=""
    return res
                
            
            
           

if __name__=="__main__":
    worksheet =[]
    with open("input.txt","r") as f:
        for line in f:
            worksheet.append(line.strip("\n"))
    print(solution(worksheet))
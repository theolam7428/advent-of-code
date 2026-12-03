def solution(worksheet:[[]]):
    pass

if __name__=="__main__":
    worksheet =[]
    with open("input.txt","r") as f:
        for line in f:
            row = line.split()
            if row[0].isdigit():
                row = list(map(int,row))
            
            worksheet.append(row)
    print(worksheet)
    print(solution(worksheet))
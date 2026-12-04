def solution(barcode:str) -> int:
    res = 0
    return res

if __name__ == "__main__":
    barcode= ""
    with open("input.txt",'r') as file:
        for line in file:
            barcode += line.strip("\n")
    print(solution(barcode))
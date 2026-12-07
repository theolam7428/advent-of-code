def solution(barcode:str) -> int:
    res = 1
    def shortest(barcode, currentLength):
        solution = []
        while len(solution) < currentLength:
            solution.append("")
        barcodeIndex = -1
        for ch in barcode:
            barcodeIndex += 1
            if ch == "?":
                continue
            solutionIndex = barcodeIndex % currentLength
            if solution[solutionIndex] == "":
                solution[solutionIndex] = ch
                continue
            if solution[solutionIndex] != ch:
                return False
        return True
    while res < len(barcode):
        if shortest(barcode, res):
            break
        res += 1
    return res

if __name__ == "__main__":
    barcode= ""
    with open("input.txt",'r') as file:
        for line in file:
            barcode += line.strip("\n")
    print(solution(barcode))
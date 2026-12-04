#Source solution: https://www.youtube.com/watch?v=ljb9xJEAH9M

PATTERNS = 'roygbv'

def check(barcode, d):
    if d == len(barcode):
        return True
    for i in range(d):
        vals = set()
        for j in range(i, len(barcode),d):
            vals.add(barcode[j])
            print(f"{d}:{i}:{j}:{vals}")

        if len(vals) > 2 or (len(vals) == 2 and '?' not in vals):
            return False
    return True

def solution(barcodes:[str]) -> int:
    res = 0
    for barcode in barcodes:
        for d in range(1,1+len(barcode)):
            
            if check(barcode,d):
                print(barcode, d)
                res += d
                break
    return res

if __name__ == "__main__":
    barcodes = []
    with open("input.txt",'r') as file:
        for line in file:
            barcodes.append(line.strip())
    print(solution(barcodes))
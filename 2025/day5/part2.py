def mergeIntervals(intervals:[tuple]):
    intervals.sort(key=lambda x:x[0])
    merged = [intervals[0]]
    
    for current in intervals[1:]:
        last = merged[-1]
        if current[0] <= last[1]:
            last[1] = max(last[1], current[1])
        else: 
            merged.append(current)
    return merged

def solution(ranges:[list]):
    ranges = mergeIntervals(ranges)
    total = 0
    for ids in ranges:
        l,r = ids[0],ids[1]
        total += r-l+1

    return total

if __name__== "__main__":
    ranges = []
    with open("input.txt","r") as f:
        #Parse ranges
        for line in f:
            if line == '\n':
                break
            left,right = line.strip().split("-")
            ranges.append([int(left),int(right)])
        
       
   
    print(solution(ranges))
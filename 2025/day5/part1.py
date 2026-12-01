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



def solution(ranges:[tuple], ingredients: [str]):
    ranges = mergeIntervals(ranges)
    ingredients.sort()
    fresh = 0
    j=0
    for ingredient in ingredients:
        while j < len(ranges) and ranges[j][1]<ingredient:
            j+= 1
        if j ==len(ranges):
            break
        if ranges[j][0]<=ingredient <= ranges[j][1]:
            fresh += 1
    return fresh


if __name__== "__main__":
    ranges = []
    ingredients = []
    with open("input.txt","r") as f:
        #Parse ranges
        for line in f:
            if line == '\n':
                break
            left,right = line.strip().split("-")
            ranges.append([int(left),int(right)])
        
        #Ingredients
        for line in f:
            ingredients.append(int(line.strip()))
   
    print(solution(ranges,ingredients))
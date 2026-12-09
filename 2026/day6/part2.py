#Answer from https://topaz.github.io/paste/#XQAAAQB0EAAAAAAAAAARiEJGPfQWNG6xo4rUnrU/FzgTXmJOWQF53DaV6F4jcQsDsZs/mYVTr44+AFCZFK9N872JzIUX9rmqXUemFr1ZvbTUIAqz1FuNPKjxHPTw6HuwDXCFUcZ3OF45ojBNU3xAVGON+p6mnTGXZO8U3abnmbL487aoSVu6TMYigf4oAn3bEXmyt5p91jcmk6a2KFhizxfOVoDR5lFxN7+PVfbzyBY5apSLvbiCxLmz5qxD04qWnT/AWUEH42SypNKFPUlXGCuLfrMvExueQ+ws1aF16Sf5H0oodvG7u+W9DfMs6BEpnolwLGiFjYy6T4AcBjLUA4ZZwmhppl4STBL+G5s82rxIXmke0a5ZXynqMfpdMpvSrXJlSj/pGX2pnGH+x9xXANoAN6+6/ekVtQ8a4Q0sFQ2pMuKEl4tIlw1zEgHy5aT3w+XdwCzFrh/QDrxSfKYfYnkD7xk3SKS42HxEPBrYmKJdvJS+7A/+svsBDgPIjXI9BAZf8Ji3unsCOf/t2YaMOJVoT18PcV72sAdWyMfDCb9v4s001gD0e8OX3Ke8On+Zfrl48zGpbeDRuv724uCrStn0Ydsd7XRKfwzqcozvXcNTsk2W6avOxnLU1eClatSU7jFHb2lgzf/t7hO/IEIrg17OB1jRXGIH6ZT9ANfA1vByEHmBwIBqZuUPPe7OO5WqDF8MKahP08Zt02v9zbaMgC6ciq0PrZ1jX8aQlG4c6OnWurOmU9G3LMtDoxB96qt2o7Lpc6ZgtO46MkBKaRrybLsokREfRsRWRSjCpz9VgrLX2gfkgpcVNHQXAZFQug1KxpGY6oh/m1GYzVC9s2T/HgHd3iLrbcbfPEOBTB/tSWcR3e02euYvw2YQSRmgtLPE8CtU19biUzeeD5V7gDOR/DhiMMn7f6BsMdP7bkskc4dIq5ZL5aWXFUu8ysn4SKpkny3yv8+k6cGRFFyGG5k1AEUBTXqhh7RSrIYUxrNtpQxV/zFq1oP9xoWPVhtjfnmRx2s7vFHPBRCFd05P+RK2NCkIrRLuiia4xRhriVvISQbgiA/VwWmMDOlDqiJV8Sk5ZHZ+WpFZMiB6UiT8vzFw4+BUFt3ek+UP6fOYCXTCa/NndTY2XolSffCexQrZ2bViEOy/Jlt9ctiKkalpY/T7xgZ21OuojMKbM2snJ5zgEQUoSpN16qjTqT3GTSQqhz+BmEJRGrQ9+1Eua6py5ql4uy2LVaU23UGS+1O9uGcbbwcdBnOXRUonVFm7C1Kxiyulw/BVH4HcHr1jxMtWvSAYnAlMLuytCpfdiybBlGZkW/ehwpiqXIVc44RhWx7d0yDdpv7q6VgRT/g8Zl5b1DcxTPNRDTz3lmP2GNE+GGOVmvt4AZ7qs27svIMuhSt31usimSO4rz9dBC++F3T5no7xddM2uy5+TlCS5BeNmFeAoQX2CUjUDf6XCL1cRRThcccY9ClhSIXVFPEQaD30+ugFPjzA/ij8iaDnHzwp/0nS8vUXe2zZEvdqGTjaOufDe9XkLFZxOBpY75RrP7fOwa+Nw0Z70KacF5COFl6CNmkwCUPLCZTudGwa1yG7xVIaC0/D5OtceHTF27jii7aH7fgX0FY9ZCd/BJpqJSTbPjROyy1JiErjaAG6ui+7Sed1BtVhN2rAKqLDmTfRGd7kISYWLYxD/LOESHcXv7XPFniXckyZH33u6O703n3G6ib0mlL/9pVYkphOZWahDzaY8NqGcB+2MTj6u+WqpIRHeUy7lJBYDoubEjj+ySAwGCuVsCeTf/9NyqwA

from collections import deque
def solution(instructions, light)->(int,int):
    graph = {}
    
    for line in instructions:
        edge, lights = line.split("-")
        edge = int(edge)
        lights = [int(node) for node in lights.split(",")]

        # undirectional connection
        graph.setdefault(edge, [])

        for l in lights:
            graph[edge].append(l)
            graph.setdefault(l, []).append(edge)
            
    anchors = [(1,(47,30)), (2,(29,59)),(3,(56,35))]
       
    
    def bfs(start):
            distances = {start:0}
            queue = deque([start])
            while queue:
                current = queue.popleft()
                for neighbor in graph[current]:
                    if neighbor not in distances:
                        distances[neighbor] = distances[current] + 1
                        queue.append(neighbor)
            return distances
   
    
    corners = [point for point in graph if len(graph[point]) == 2]

    top_left = None
    for corner in corners:
        results = set()
        for target, (y, x) in anchors:
            results.add(x + y - bfs(target)[corner])

        if len(results) == 1:
            top_left = corner
            break
    assert top_left
    top_right = None
    for corner in corners:
        results = set()
        for target, (y, x) in anchors:
            results.add(x - y + bfs(target)[corner])

        if len(results) == 1:
            top_right = corner
            break
    
    assert top_right

    
    #top left coor from anchor 1
     # tl_x + tl_y = x + y - distance(tl, pt)
    # tr_x - tr_y = x - y + distance(tr, pt)
    tl = (anchors[0][1][0] + anchors[0][1][1]) - bfs(top_left)[anchors[0][0]]
    tr = (anchors[0][1][1] - anchors[0][1][0]) + bfs(top_right)[anchors[0][0]]
    tl_x = (tl+tr-bfs(top_left)[top_right]) // 2
    tl_y = tl-tl_x
    
    #Top right
    tr_y = tl_y
    tr_x = tl_x + bfs(top_left)[top_right]

   
    tl_distance = bfs(top_left)[light]
    tr_distance = bfs(top_right)[light]
    
    light_y = (tl_distance + tl_x + tl_y -tr_x+tr_y+tr_distance) // 2
    light_x = tr_x - tr_y - tr_distance + light_y
    return (light_y,light_x)
   

with open("input.txt","r") as file:
    instructions = []
    for line in file:
        instructions.append(line.strip())
    print(solution(instructions,2026))
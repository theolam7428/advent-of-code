from collections import deque
def solution(instructions):
    #parse input
    graph = {}
    
    for line in instructions:
        edge, lights = line.split("-")
        edge = int(edge)
        lights = [int(node) for node in lights.split(",")]

        # undirectional connection
        graph.setdefault(edge, [])

        for light in lights:
            graph[edge].append(light)
            graph.setdefault(light, []).append(edge)
    
    
        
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
    eccentricities = {}
    for light in graph:
        distances = bfs(light)
        
        eccentricities[light] = max(distances.values())
    
    center = min(eccentricities, key=eccentricities.get)
    print(graph)
    return center
    
        

        
with open("input.txt","r") as file:
    instructions = []
    for line in file:
        instructions.append(line.strip())
    print(solution(instructions))
import time
class Waypoint:
    def __init__(self, data):
        self.data = data
        self.next = None




def createWaypoints(start_point: str = "r") -> Waypoint:
   #Init node
   red = Waypoint("r")
   orange = Waypoint("o")
   yellow = Waypoint("y")
   green = Waypoint("g")
   blue = Waypoint("b")
   violet = Waypoint("v")

   #Link node
   red.next = orange
   orange.next = yellow
   yellow.next = green
   green.next = blue
   blue.next = violet
   violet.next = red
   
   #Map
   waypoints = {
        "r": red,
        "o": orange,
        "y": yellow,
        "g": green,
        "b": blue,
        "v": violet
    }

   return waypoints.get(start_point)

def calculateDistance(waypoint:Waypoint, destination:str):
    stepCount = 0 
    if waypoint.data == destination:
        return 6
    while waypoint.data != destination:
        stepCount += 1
        waypoint = waypoint.next
    return stepCount
    

def solution(instruction:str):
    start = createWaypoints("r")
    stepCount = 0
    i = 0
    distances = []
    for i in range(len(instruction)):
        distance = calculateDistance(start, instruction[i])
        distances.append((instruction[i], distance))
    distances.sort(key= lambda distance: distance[1], reverse=True)
    
    newProgram = ""
    
    for distance in distances:
        newProgram += ""+distance[0] 
    
    for waypoint in newProgram:
            #Move to next waypoint immediately
            if waypoint ==  start.data:
               stepCount += 6
               continue
            
            #Move step by step
            while waypoint != start.data:
               start = start.next
               stepCount += 1
    return stepCount

def optimalSolution(instruction: str) -> int:
    colors = "roygbv"

    # Count occurrences of each color
    counts = {color: instruction.count(color) for color in colors}

    current = 0  # Start at red
    total_distance = 0

    while sum(counts.values()) > 0:
        best_color = None
        best_distance = -1

        # Find the available color with maximum distance
        for i, color in enumerate(colors):
            if counts[color] == 0:
                continue

            distance = (i - current) % 6

            # Same waypoint means a full revolution
            if distance == 0:
                distance = 6

            if distance > best_distance:
                best_distance = distance
                best_color = color

        # Execute the selected instruction
        total_distance += best_distance
        current = colors.index(best_color)
        counts[best_color] -= 1

    return total_distance

        

    

   


if __name__ == "__main__":
    instruction = ""
    with open("input.txt","r") as f:
        instruction = f.readline().strip()
    start = time.perf_counter()
    print(solution(instruction))
    end = time.perf_counter()
    print("Solution:" + str(end-start))

    start = time.perf_counter()
    print(optimalSolution(instruction))
    end = time.perf_counter()
    print("optimalSolution:" + str(end-start))

class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def createWaypoints(start_point: str = "r") -> Node:
   #Init node
   red = Node("r")
   orange = Node("o")
   yellow = Node("y")
   green = Node("g")
   blue = Node("b")
   violet = Node("v")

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

def solution(instruction:str):
    start = createWaypoints("r")
    stepCount = 0

    for waypoint in instruction:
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
    current = 0
    distance = 0

    for waypoint in instruction:
        target = colors.index(waypoint)

        steps = (target - current) % 6

        if steps == 0:
            steps = 6

        distance += steps
        current = target

    return distance

    

if __name__ == "__main__":
    instruction = ""
    with open("input.txt","r") as f:
        instruction = f.readline().strip()
    print(solution(instruction))
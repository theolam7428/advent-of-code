def parseRotation(rotation:str):
  direction = rotation[0]
  if direction == "L":
    return -(int(rotation[1:]))
  return int(rotation[1:])



def decode(point:int, rotations:[str]):
  password = 0
  for rotation in rotations:
    value = parseRotation(rotation)
    total = point + value
    if value > 0:
       password += total // 100 -point // 100
    elif value < 0:
       password += (point-1) // 100 - (total-1)//100
    point = total %100
  return password


rotations = []
with open("input.txt","r") as f:
    for line in f:
        rotations.append(line.strip())


starting_point = 50
print(decode(starting_point, rotations))
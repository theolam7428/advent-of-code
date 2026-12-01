def parseRotation(rotation:str):
  direction = rotation[0]
  if direction == "L":
    return -(int(rotation[1:]))
  return int(rotation[1:])


def decode(point:int, rotations:[str]):
  password = 0
  for rotation in rotations:
    value = parseRotation(rotation)
    point = (point+value)%100
    if point == 0 :
      password += 1
  return password


rotations = []
with open("input.txt","r") as f:
    for line in f:
        rotations.append(line.strip())


starting_point = 50
print(decode(starting_point, rotations))
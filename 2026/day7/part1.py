def solution(instructions:str) -> (int,int):
    coordinates = {}
    formulas = {}
    stack = ["SHOVEL"] #store need to solve var

    
    def parse(sentence:str):
        parts = sentence.split()
        var = parts[0]
        
        if "at" in sentence:
            coordinate = parts[-1].split(",")
            x,y = int(coordinate[0]), int(coordinate[1])
            coordinates[var]=(x,y)
            
        elif "between" in sentence:
            a,b = parts[-3], parts[-1]
            if a in coordinates and b in coordinates:
                coordinates[var] = ( (coordinates[a][0] + coordinates[b][0]) // 2, (coordinates[a][1] + coordinates[b][1]) // 2 )
            else:
                formula = lambda coor:( (coor[a][0] + coor[b][0]) // 2, (coor[a][1] + coor[b][1]) // 2 )
                formulas[var] = formula
                stack.append(a)
                stack.append(b)
        elif "from" in sentence:
            varFrom = parts[-1]
            coordinate = parts[2].split(",")
            x, y = int(coordinate[0]), int(coordinate[1])
            if varFrom in coordinates:
                coordinates[var] =  (coordinates[varFrom][0] + x, coordinates[varFrom][1]+y)
            else:
                formulas[var] = lambda coor: (coor[varFrom][0] + x, coor[varFrom][1]+y)
                stack.append(varFrom)
    
    
    while stack:
        top = stack[-1]
        sentence = [line for line in instructions if line.startswith(f"{top} ")][0]
        parse(sentence)
        if top in coordinates:
            #Solved
            stack = stack[:-1]
        else:
            for variable, formula in formulas.items():
                try:
                    coordinates[top] = formula(coordinates)
                    formulas.pop(top,None)
                    break
                except:
                    if variable not in stack:
                        stack.append(variable)

    return coordinates["SHOVEL"]


with open("input.txt",'r') as file:
    print(solution(file.readlines()))

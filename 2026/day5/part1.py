from itertools import product
import sys

def solution(combinations:[]) ->int:
    displays = set()
    for com in combinations:
        display = "0"

        for button in com:
            if button.isdigit():
                if display.startswith("0"):
                    display = button
                else:
                    display += button
                 
            elif '*' in button:
                value = int(display) * int(button[1])
                display = str(value)
                 
            elif '/' in button:
                value = int(display) // int(button[1])
                display = str(value)
                 
            elif "->" in button:
                display = display.replace(button[0], button[3])
                 
            elif "oct" in button:
                value = oct(int(display))[2:]
                display = str(value)
                 
            elif "bksp" in button:
                if len(display)<2:
                    display = "0"
                     
                else:
                    display = display[:len(display)-1]
        displays.add(int(display))        
        
    return sum(displays)

with open("input.txt","r") as file:
    buttons = [button.strip("[]") for button in file.readline().strip().split()]
    combinations = []
    for i in range(1,4):
        combinations += [_ for _ in product(buttons,repeat=i)]

    print(solution(combinations))
    
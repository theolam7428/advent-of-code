from itertools import product
from collections import deque

def solution(buttons:[str]) ->int:
    displays = set(["0"])
    queue = deque(displays)
    
    def press(display, button):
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
        return display if len(display) <= 4 else "0"
       
    while queue:
        display = queue.pop()
        
        for button in buttons:
            new_display = press(display,button)
            if new_display is not None and new_display not in displays:
                queue.append(new_display)
                displays.add(new_display)
    return sum([int(num) for num in displays])

with open("input.txt","r") as file:
    buttons = [button.strip("[]") for button in file.readline().strip().split()]
   
    print(solution(buttons))
    
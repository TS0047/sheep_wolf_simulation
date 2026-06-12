import numpy as np
import keyboard
import random 
import time
#the void or ground is zero

matrix = np.zeros((10, 10))

#the sheep is 1
sheep = [0,0]

#the wolf is 2
wolf = [9,9]

while True:
    if keyboard.is_pressed('q'):
        break
    
    #kill sheep
    if sheep == wolf:
        print("The wolf has caught the sheep!")
        break
    
    #move the sheep
    yaxis = random.choice([-1, 0, 1])
    xaxis = random.choice([-1, 0, 1])
    if 0 <= sheep[0] + yaxis < 10 and 0 <= sheep[1] + xaxis < 10:
        sheep[0] += yaxis
        sheep[1] += xaxis

    #move the wolf
    wolf[0] += 1 if (sheep[0] > wolf[0]) else -1 if (sheep[0] < wolf[0]) else 0
    wolf[1] += 1 if (sheep[1] > wolf[1]) else -1 if (sheep[1] < wolf[1]) else 0

    for i in range(10):
        for j in range(10):
            if [i, j] == sheep:
                print("S", end=" ")
            elif [i, j] == wolf:
                print("W", end=" ")
            else:
                print(".", end=" ")
        print()
    time.sleep(0.5)  # Add a small delay to make the simulation visible
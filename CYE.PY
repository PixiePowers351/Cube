import os
import keyboard
import copy
import time

col = ("g", "o","b", "r", "y", "w")
maps = ("f","r","b","l","u","d")
size = (3,3)

colMap = '🟩🟧🟦🟥🟨⬜'
colMap = {col[x]:colMap[x] for x in range(6)}

#create a cube map with this info (3x3)
cube = {maps[key]:[[col[key] for x in range(size[1])] for y in range(size[0])] for key in range(6)}

#display front / any other color by transposing color to icons
def display(t=0.2):
    os.system('cls')
    buffer = "\n".join(["".join([colMap[x] for x in y]) for y in cube['f']])
    print(buffer)
    time.sleep(t)

display()

#allow movement via keyboard to different orientations
orientKeys = ("up","down","left","right", "z", "x")
negatives = ("down", "right", "z") #keys we need to remap in opposite
turnKeys = ("r","l","d","u", "b","f") #what movement best stimulates each full movement

keyMaps = {"up":"fubd", "left":"frbl", "x":"urdl"} #notation eg. front --> (**becomes) up --> back --> down --> front
keyMaps['down'] = keyMaps['up'][::-1]
keyMaps['right'] = keyMaps['left'] [::-1]
keyMaps['z'] = keyMaps['x'][::-1]

#add layer turning

while True:
    for key in orientKeys:
        if keyboard.is_pressed(key):
            loop = keyMaps[key]
            layers = [copy.deepcopy(cube[side]) for side in loop]
            layers = [layers[-1]]  + layers[:-1]

            for layer in range(len(loop)):
                cube[loop[layer]] = layers[layer]
            
            display()

    for n,key in enumerate(turnKeys):
        if keyboard.is_pressed(key):
            stimKey = orientKeys[n]
            
            #turn just part of the face
            if stimKey in negatives:
                #rotate 
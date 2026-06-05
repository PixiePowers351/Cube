import time
import os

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

class Constants:
    rotationMap = [(0,x) for x in range(size[0])] + [(x, size[0]-1) for x in range(size[1])] + [(size[1]-1,x) for x in range(size[0])][1:][::-1] + [(x, 0) for x in range(size[0])][1:][::-1]

    ""
def rotate():
    pass

import pygame
import random
import LTPmath

pygame.init()

res = (600,600)
grid_block_size = 30
grid={}
for i in range(int(res[0]/grid_block_size)):
    for j in range(int(res[1]/grid_block_size)):
        vector = (i*grid_block_size,j*grid_block_size)
        grid[vector] = "air"

height = int(res[1]/grid_block_size)
width = int(res[0]/grid_block_size)

print(grid)

clock = pygame.time.Clock()

White = (255,255,255)
Black = (0,0,0)
Red = (255,0,0)
Gray = (200,200,200)

DISPLAY_TITLE = "Snake"
DISPLAY_COLOR = White
PG_DISPLAY = pygame.display

DISPLAY = PG_DISPLAY.set_mode(res)
PG_DISPLAY.set_caption(DISPLAY_TITLE)

diff = 2

FPS = 60

MAINFPS = 1
MAINFPSCAP = 11

accumulatedDt = 0

APPLES = []

RUNNING = True

center=(DISPLAY.get_width()/2,DISPLAY.get_height()/2)
PLAYER = {
    'pos': list(center),
    'direction': pygame.K_UP,
    'length': 0,
    'tail': [],
    'ghostTail': None
}

def spawnApple():
    FOUND = False
    spawn = None
    while not FOUND:
        spawn = (grid_block_size*random.randint(0,height),grid_block_size*random.randint(0,width))
        if grid[spawn]=="air":
            FOUND=True
    grid[spawn]="apple"

frame = 0

def handleMainframe():

    global RUNNING
    global diff
    global MAINFPS

    grid[tuple(PLAYER["pos"])] = "air"
    PLAYER["tail"].insert(0, tuple(PLAYER["pos"]))

    if PLAYER["direction"] == pygame.K_DOWN:
        PLAYER["pos"][1]+=grid_block_size
    if PLAYER["direction"] == pygame.K_UP:
        PLAYER["pos"][1]-=grid_block_size
    if PLAYER["direction"] == pygame.K_LEFT:
        PLAYER["pos"][0]-=grid_block_size
    if PLAYER["direction"] == pygame.K_RIGHT:
        PLAYER["pos"][0]+=grid_block_size

    if not tuple(PLAYER["pos"]) in grid.keys():
        print("GAME OVER\nStay in bounds or get killed")
        RUNNING = False
        return

    if grid[tuple(PLAYER["pos"])] == "apple":
        PLAYER['length'] += 1
        if PLAYER['length'] == LTPmath.fibonacci(diff) and not MAINFPS == MAINFPSCAP:
            MAINFPS+=1
            diff+=1
            print(MAINFPS, diff)

    grid[tuple(PLAYER["pos"])] = "head"

    DISPLAY.fill(White)

    if len(PLAYER["tail"]) > PLAYER["length"] or PLAYER["length"]==0:
        PLAYER["ghostTail"] = PLAYER["tail"][-1]
        PLAYER["tail"].pop()
    
    for part in PLAYER["tail"]:
        if part == tuple(PLAYER["pos"]) or PLAYER["ghostTail"]==tuple(PLAYER["pos"]):
            print('GAME OVER \nDo not eat your own tail !')
            RUNNING = False
        grid[part] = "tail"

    # all computing finished 

    for tilePos in grid:
        tile = grid[tilePos]
        if tile == "head":
            pygame.draw.rect(DISPLAY, Black, [tilePos[0],tilePos[1], grid_block_size, grid_block_size])
        if tile == "tail":
            if not tilePos in PLAYER["tail"]:
                grid[tilePos]="air"
            else:
                pygame.draw.rect(DISPLAY, Gray, [tilePos[0],tilePos[1], grid_block_size, grid_block_size])

        if tile == "apple":
            pygame.draw.rect(DISPLAY, Red, [tilePos[0],tilePos[1], grid_block_size, grid_block_size])

    spawnApple()

while RUNNING:

    deltaTime = clock.tick(60)
    accumulatedDt += deltaTime

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print("quit")
            RUNNING = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                PLAYER["direction"] = pygame.K_DOWN
            if event.key == pygame.K_UP:
                PLAYER['direction'] = pygame.K_UP
            if event.key == pygame.K_LEFT:
                PLAYER['direction'] = pygame.K_LEFT
            if event.key == pygame.K_RIGHT:
                PLAYER['direction'] = pygame.K_RIGHT

    FDT = frame / (FPS/MAINFPS) # frame divided TIme

    while accumulatedDt > 1000 / MAINFPS:
        handleMainframe()
        accumulatedDt-=1000/MAINFPS

    PG_DISPLAY.update()
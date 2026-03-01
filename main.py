import pygame
import sys
import random
import math
import heapq
import time

pygame.init()

# ----------------------------
# WINDOW SETTINGS
# ----------------------------
WINDOW_WIDTH = 1100
WINDOW_HEIGHT = 700
CONTROL_PANEL_WIDTH = 250

ROWS = 20
COLS = 25
CELL_SIZE = min(
    (WINDOW_WIDTH - CONTROL_PANEL_WIDTH) // COLS,
    WINDOW_HEIGHT // ROWS
)

GRID_OFFSET_X = CONTROL_PANEL_WIDTH
GRID_OFFSET_Y = 0

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Dynamic Pathfinding Agent")

font = pygame.font.SysFont("Arial", 18)

# ----------------------------
# COLORS
# ----------------------------
WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,120,120)
GREEN = (0,200,0)
BLUE = (100,100,255)
YELLOW = (255,255,0)
GREY = (200,200,200)
LIGHT_GREY = (230,230,230)

# ----------------------------
# NODE CLASS
# ----------------------------
class Node:
    def __init__(self,r,c):
        self.r=r
        self.c=c
        self.obstacle=False
        self.g=float('inf')
        self.h=0
        self.f=float('inf')
        self.parent=None

    def __lt__(self,other):
        return False

# ----------------------------
# GRID FUNCTIONS
# ----------------------------
def create_grid():
    return [[Node(r,c) for c in range(COLS)] for r in range(ROWS)]

def generate_initial_obstacles(grid,density=0.25):
    for r in range(ROWS):
        for c in range(COLS):
            if random.random()<density:
                grid[r][c].obstacle=True

# ----------------------------
# HEURISTIC
# ----------------------------
def heuristic(a,b,type):
    if type=="Manhattan":
        return abs(a.r-b.r)+abs(a.c-b.c)
    else:
        return math.sqrt((a.r-b.r)**2+(a.c-b.c)**2)

# ----------------------------
# SEARCH
# ----------------------------
def reset_nodes(grid):
    for row in grid:
        for n in row:
            n.g=float('inf')
            n.f=float('inf')
            n.parent=None

def neighbors(node,grid):
    result=[]
    for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
        r=node.r+dr
        c=node.c+dc
        if 0<=r<ROWS and 0<=c<COLS:
            if not grid[r][c].obstacle:
                result.append(grid[r][c])
    return result

def search(grid, start, goal, algorithm, heuristic_type):

    reset_nodes(grid)

    open_set = []
    open_hash = set()
    closed_set = set()

    visited = []
    frontier = []

    start_time = time.time()

    start.g = 0
    start.h = heuristic(start, goal, heuristic_type)
    start.f = start.h if algorithm == "GBFS" else start.g + start.h

    heapq.heappush(open_set, (start.f, start))
    open_hash.add(start)

    while open_set:

        _, current = heapq.heappop(open_set)

        if current in closed_set:
            continue

        open_hash.discard(current)
        closed_set.add(current)
        visited.append(current)

        if current == goal:
            end_time = time.time()

            path = []
            while current:
                path.append(current)
                current = current.parent
            path.reverse()

            return path, visited, list(open_hash), \
                   len(visited), len(path), \
                   round((end_time - start_time) * 1000, 2)

        for n in neighbors(current, grid):

            if n in closed_set:
                continue

            temp_g = current.g + 1

            if algorithm == "A*":
                if temp_g < n.g:
                    n.g = temp_g
                    n.h = heuristic(n, goal, heuristic_type)
                    n.f = n.g + n.h
                    n.parent = current

                    if n not in open_hash:
                        heapq.heappush(open_set, (n.f, n))
                        open_hash.add(n)

            else:  # GBFS
                n.h = heuristic(n, goal, heuristic_type)
                n.f = n.h
                n.parent = current

                if n not in open_hash:
                    heapq.heappush(open_set, (n.f, n))
                    open_hash.add(n)

    return [], visited, [], 0, 0, 0

# ----------------------------
# DYNAMIC OBSTACLES
# ----------------------------
def dynamic_update(grid,start,goal):
    # Add obstacle
    if random.random()<0.03:
        r=random.randint(0,ROWS-1)
        c=random.randint(0,COLS-1)
        if grid[r][c] not in [start,goal]:
            grid[r][c].obstacle=True

    # Remove obstacle
    if random.random()<0.03:
        r=random.randint(0,ROWS-1)
        c=random.randint(0,COLS-1)
        if grid[r][c] not in [start,goal]:
            grid[r][c].obstacle=False

# ----------------------------
# UI ELEMENTS
# ----------------------------
class Dropdown:
    def __init__(self,x,y,w,h,options):
        self.rect=pygame.Rect(x,y,w,h)
        self.options=options
        self.selected=options[0]
        self.expanded=False

    def draw(self):
        pygame.draw.rect(screen,LIGHT_GREY,self.rect)
        pygame.draw.rect(screen,BLACK,self.rect,1)
        screen.blit(font.render(self.selected,True,BLACK),
                    (self.rect.x+5,self.rect.y+5))

        if self.expanded:
            for i,opt in enumerate(self.options):
                r=pygame.Rect(self.rect.x,
                              self.rect.y+(i+1)*self.rect.height,
                              self.rect.width,self.rect.height)
                pygame.draw.rect(screen,WHITE,r)
                pygame.draw.rect(screen,BLACK,r,1)
                screen.blit(font.render(opt,True,BLACK),
                            (r.x+5,r.y+5))

    def handle(self,event):
        if event.type==pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.expanded=not self.expanded
            elif self.expanded:
                for i,opt in enumerate(self.options):
                    r=pygame.Rect(self.rect.x,
                                  self.rect.y+(i+1)*self.rect.height,
                                  self.rect.width,self.rect.height)
                    if r.collidepoint(event.pos):
                        self.selected=opt
                self.expanded=False

class Button:
    def __init__(self,x,y,w,h,text):
        self.rect=pygame.Rect(x,y,w,h)
        self.text=text

    def draw(self):
        pygame.draw.rect(screen,BLUE,self.rect)
        pygame.draw.rect(screen,BLACK,self.rect,1)
        screen.blit(font.render(self.text,True,WHITE),
                    (self.rect.x+15,self.rect.y+7))

    def clicked(self,pos):
        return self.rect.collidepoint(pos)

# ----------------------------
# DRAW GRID
# ----------------------------
def draw_grid(grid,path,visited,frontier,
              visited_count,path_len,exec_time):

    screen.fill(WHITE)

    for r in range(ROWS):
        for c in range(COLS):
            node=grid[r][c]
            rect=pygame.Rect(
                GRID_OFFSET_X + c*CELL_SIZE,
                GRID_OFFSET_Y + r*CELL_SIZE,
                CELL_SIZE,CELL_SIZE)

            color=WHITE
            if node.obstacle: color=BLACK
            if node in visited: color=RED
            if node in frontier: color=YELLOW
            if node in path: color=GREEN

            pygame.draw.rect(screen,color,rect)
            pygame.draw.rect(screen,GREY,rect,1)

    info=f"Visited: {visited_count} | Path: {path_len} | Time(ms): {exec_time}"
    screen.blit(font.render(info,True,BLACK),(10,500))

# ----------------------------
# MAIN
# ----------------------------
def main():
    grid=create_grid()
    generate_initial_obstacles(grid)

    start=grid[0][0]
    goal=grid[ROWS-1][COLS-1]
    start.obstacle=False
    goal.obstacle=False

    algo_dd=Dropdown(20,20,180,30,["A*","GBFS"])
    heu_dd=Dropdown(20,70,180,30,["Manhattan","Euclidean"])
    start_btn=Button(20,130,180,35,"START")
    reset_btn=Button(20,180,180,35,"RESET GRID")

    path=[]; visited=[]; frontier=[]
    visited_count=path_len=exec_time=0
    running=True

    while running:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False

            algo_dd.handle(event)
            heu_dd.handle(event)

            if event.type==pygame.MOUSEBUTTONDOWN:
                if start_btn.clicked(event.pos):
                    path,visited,frontier,\
                    visited_count,path_len,exec_time=\
                    search(grid,start,goal,
                           algo_dd.selected,
                           heu_dd.selected)

                if reset_btn.clicked(event.pos):
                    grid=create_grid()
                    generate_initial_obstacles(grid)
                    start=grid[0][0]
                    goal=grid[ROWS-1][COLS-1]
                    start.obstacle=False
                    goal.obstacle=False
                    path=[]; visited=[]; frontier=[]
                    visited_count=path_len=exec_time=0

        dynamic_update(grid,start,goal)

        if path:
            for node in path:
                if node.obstacle:
                    path,visited,frontier,\
                    visited_count,path_len,exec_time=\
                    search(grid,start,goal,
                           algo_dd.selected,
                           heu_dd.selected)
                    break

        draw_grid(grid,path,visited,frontier,
                  visited_count,path_len,exec_time)

        algo_dd.draw()
        heu_dd.draw()
        start_btn.draw()
        reset_btn.draw()

        pygame.display.update()

    pygame.quit()
    sys.exit()

main()

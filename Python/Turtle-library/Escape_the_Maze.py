#A game that builds a new maze each time, and colou move with the arrow kecols until colou reach the exit.
import random
import turtle

def build_Maze(gridsize) :
    TheGrid=[]
    for i in range(gridsize):
        line = []
        for j in range(gridsize):
            line.append(1)
        TheGrid.append(line)
    stack = [(1, 1)]
    while len(stack) > 0:
        current_cell = stack[-1] # last room in the stack
        row, col = current_cell
        TheGrid[row][col] = 0
        neighbors = find_neighbors(row, col, TheGrid)
        if len(neighbors) > 0:
            next_cell = random.choice(neighbors)
            next_row, next_col = next_cell
            wall_row = (row + next_row) // 2
            wall_col = (col + next_col) // 2
            TheGrid[wall_row][wall_col] = 0
            stack.append(next_cell)
        else:
            stack.pop() # no more neighbors, backtrack
    return TheGrid

def print_Maze(TheGrid):
    for i in range(len(TheGrid)):
        for j in range(len(TheGrid[i])):
            if TheGrid[i][j] == 1:
                print("██", end="")
            else:
                print("  ", end="")
        print()

def find_neighbors(row, col, TheGrid):
    neighbors = []
    if row > 1 and TheGrid[row-2][col] == 1: # up
        neighbors.append((row-2, col)) 
    if row < len(TheGrid)-2 and TheGrid[row+2][col] == 1: # down
        neighbors.append((row+2, col))
    if col > 1 and TheGrid[row][col-2] == 1: # left
        neighbors.append((row, col-2))
    if col < len(TheGrid)-2 and TheGrid[row][col+2] == 1: # right
        neighbors.append((row, col+2))
    return neighbors

# screen
screen = turtle.Screen()
screen.title("Escape the Maze")
screen.bgcolor("#FFF0F5")
screen.setup(width=700, height=700)
screen.tracer(0)

# turtle
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.color("#6D2E5B")

def squere_draw(x, y,size):
    pen.up()
    pen.goto(x, y)
    pen.pendown()
    pen.begin_fill()
    for _ in range(4):
        pen.forward(size)
        pen.right(90)
    pen.end_fill()
    pen.penup()

def draw_Maze(TheGrid, size):
    start_x = -len(TheGrid[0]) * size / 2
    start_y = len(TheGrid) * size / 2
    for i in range(len(TheGrid)):
        for j in range(len(TheGrid[i])):
            if TheGrid[i][j] == 1:
                squere_draw(start_x + j*size, start_y - i*size, size)

maze = build_Maze(31)
draw_Maze(maze, 20) # 20px is the size of each square in the maze

screen.update()
turtle.done()
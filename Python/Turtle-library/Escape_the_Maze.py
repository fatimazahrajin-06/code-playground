#A game that builds a new maze each time, and colou move with the arrow kecols until colou reach the exit.
import random
import turtle

print("Escape the Maze")
sizeG = int(input("Enter the size of the maze : "))
best_score = None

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
screen.bgcolor("black")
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
    pen.color("#6D2E5B")
    pen.pendown()
    pen.begin_fill()
    pen.fillcolor("#6D2E5B")
    for _ in range(4):
        pen.forward(size)
        pen.right(90)
    pen.end_fill()
    pen.penup()

def draw_Maze(TheGrid, size): 
    start_x = -len(TheGrid[0]) * size / 2 
    start_y = len(TheGrid) * size / 2
    
    TheGrid[1][0] = 0
    TheGrid[len(TheGrid)-2][len(TheGrid[0])-1] = 0
    
    for i in range(len(TheGrid)):
        for j in range(len(TheGrid[i])):
            if TheGrid[i][j] == 1:
                squere_draw(start_x + j*size, start_y - i*size, size)

def draw_colou(x, y, size, color):
    pen.up()
    pen.goto(x, y)
    pen.pendown()
    pen.color(color)
    pen.begin_fill()
    for _ in range(4):
        pen.forward(size)
        pen.right(90)
    pen.end_fill()
    pen.penup()

def find_open_neighbors(row, col, TheGrid):
    neighbors = []
    if row > 0 and TheGrid[row-1][col] == 0: # up
        neighbors.append((row-1, col)) 
    if row < len(TheGrid)-1 and TheGrid[row+1][col] == 0: # down
        neighbors.append((row+1, col))
    if col > 0 and TheGrid[row][col-1] == 0: # left
        neighbors.append((row, col-1))
    if col < len(TheGrid[0])-1 and TheGrid[row][col+1] == 0: # right
        neighbors.append((row, col+1))
    return neighbors

def is_connected( TheGrid, start):
    stack = [start]
    visited = {start}
    while stack:
        current_cell = stack.pop()
        row, col = current_cell
        if TheGrid[row][col] == 0:
            neighbors = find_open_neighbors(row, col, TheGrid)           
            for neighbor in neighbors:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
    totale_cells = 0
    for row in TheGrid:
        for cell in row:
            if cell == 0:
                totale_cells += 1
    print("visited:", len(visited), "| total:", totale_cells)
    return totale_cells == len(visited)

def player_draw(x, y):
    player = turtle.Turtle()
    player.shape("turtle")
    player.penup()
    player.color("#FF0482")
    player.shapesize(0.5, 0.5)
    player.speed(0)
    player.goto(x, y) # Move turtle to an absolute position
    return player

def move_player(player, TheGrid, size):
    counter = 0
    global best_score
    start_x = -len(TheGrid[0]) * size / 2  # Calculate the starting x-coordinate based on the grid size
    start_y = len(TheGrid) * size / 2
    End = (len(TheGrid) - 2, len(TheGrid[0]) - 2)
    
    def update_title():
        screen.title(f"Escape the Maze - Steps : {counter}")    
    
    update_title()
    
    def check_win():
        x, y = player.position()
        row = int((start_y - y) // size)
        col = int((x - start_x) // size)
        if (row, col) == End:
            return True
        return False
    def win_check():
        if check_win():
            global best_score
            best_score = counter if best_score is None or counter < best_score else best_score
            player.write(f"You Win! in {counter} steps", align="center", font=("Arial", 20, "bold"))
            x, y = player.position()
            pen.penup()
            pen.goto(x, y - 40)
            pen.write(f"Best : {best_score} steps", align="center", font=("Arial", 16, "bold"))
            screen.onkey(None, "Up")
            screen.onkey(None, "Down")
            screen.onkey(None, "Left")
            screen.onkey(None, "Right")
    def move_up():
        nonlocal counter
        x, y = player.position() # Method to get the current position of the turtle
        row = int((start_y - y) // size) # Calculate the row index based on the turtle's y-coordinate
        col = int((x - start_x) // size)
        if row > 0 and TheGrid[row-1][col] == 0:
            player.sety(y + size)
            counter += 1
            screen.update()
            update_title()
            win_check()
            
    def move_down():
        nonlocal counter
        x, y = player.position()
        row = int((start_y - y) // size) # start_y - y gives the distance from the top of the grid, dividing by size gives the row index
        col = int((x - start_x) // size)
        if row < len(TheGrid)-1 and TheGrid[row+1][col] == 0:
            player.sety(y - size)
            counter += 1
            screen.update()
            update_title()
            win_check()
            
    def move_left():
        nonlocal counter
        x, y = player.position()
        row = int((start_y - y) // size)
        col = int((x - start_x) // size)
        if col > 0 and TheGrid[row][col-1] == 0:
            player.setx(x - size)
            counter += 1
            screen.update()
            update_title()
            win_check()
            
    def move_right():
        nonlocal counter
        x, y = player.position()
        row = int((start_y - y) // size)
        col = int((x - start_x) // size)
        if col < len(TheGrid[0])-1 and TheGrid[row][col+1] == 0:
            player.setx(x + size)
            counter += 1
            screen.update()
            update_title()
            win_check()
            
    screen.listen() # Listen for keyboard events
    screen.onkey(move_up, "Up")
    screen.onkey(move_down, "Down")
    screen.onkey(move_left, "Left")
    screen.onkey(move_right, "Right")

def Restart():
    global counter
    screen.clearscreen()
    screen.tracer(0)
    screen.bgcolor("black")
    screen.title("Escape the Maze - Steps : 0")
    maze = build_Maze(sizeG)
    draw_Maze(maze, 20)
    start = (1, 1)
    End = (sizeG - 2, sizeG - 2)
    player = player_draw(start[1]*20 - len(maze[0])*10 + 10, len(maze)*10 - start[0]*20 - 10)
    move_player(player, maze, 20)
    draw_colou(start[1]*20 - len(maze[0])*10, len(maze)*10 - start[0]*20, 20, "#FF69B4") # Pink for start
    draw_colou(End[1]*20 - len(maze[0])*10, len(maze)*10 - End[0]*20, 20, "#C2185B") # Red for end
    screen.onkey(Restart, "r")
    screen.listen()
    screen.update()

# Test
maze = build_Maze(sizeG)
draw_Maze(maze, 20)
start = (1, 1)
End = (sizeG - 2, sizeG - 2)
player = player_draw(start[1]*20 - len(maze[0])*10 + 10, len(maze)*10 - start[0]*20 - 10)
move_player(player, maze, 20)
Restart()

draw_colou(start[1]*20 - len(maze[0])*10, len(maze)*10 - start[0]*20, 20, "#FF69B4") # Pink for start
draw_colou(End[1]*20 - len(maze[0])*10, len(maze)*10 - End[0]*20, 20, "#C2185B") # Red for end

screen.update()
turtle.done()
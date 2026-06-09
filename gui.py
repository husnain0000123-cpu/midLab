# gui.py

# Import tkinter for GUI
import tkinter as tk

# Import DFS algorithm
from dfs import dfs

# Import A* algorithm
from astar import astar

# Import maze data from maze.py
from maze import maze, start, goal
from bfs import bfs

# Create main application window
window = tk.Tk()

# Set title
window.title("AI Maze Solver")

# Set window size
window.geometry("600x500")

# Size of each square cell
CELL_SIZE = 60

# Create drawing canvas
canvas = tk.Canvas(
    window,
    width=300,
    height=300
)

# Show canvas
canvas.pack(pady=20)


# Function to draw maze
def draw_maze():

    # Loop through each row
    for row in range(len(maze)):

        # Loop through each column
        for col in range(len(maze[row])):

            # Get current cell value
            cell = maze[row][col]

            # Calculate rectangle coordinates

            x1 = col * CELL_SIZE
            y1 = row * CELL_SIZE

            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            # Default color
            color = "white"

            # Decide color based on cell type

            if cell == "S":
                color = "green"

            elif cell == "G":
                color = "red"

            elif cell == "X":
                color = "black"

            # Draw rectangle
            canvas.create_rectangle(
                x1,
                y1,
                x2,
                y2,
                fill=color,
                outline="gray"
            )


# Draw maze immediately
draw_maze()








# Show BFS path
def run_bfs():

    # Get path from BFS algorithm
    path = bfs(
        maze,
        start,
        goal
    )

    # Draw path cells
    for row, col in path:

        # Don't color start or goal
        if (row, col) != start and (row, col) != goal:

            x1 = col * CELL_SIZE
            y1 = row * CELL_SIZE

            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            canvas.create_rectangle(
                x1,
                y1,
                x2,
                y2,
                fill="yellow",
                outline="gray"
            )

button = tk.Button(

    window,

    text="Run BFS",

    command=run_bfs
)

button.pack()






# Show DFS path
def run_dfs():

    # Get path from DFS algorithm
    path = dfs(
        maze,
        start,
        goal
    )

    # Draw path
    for row, col in path:

        # Keep start and goal colors
        if (row, col) != start and (row, col) != goal:

            # Calculate coordinates
            x1 = col * CELL_SIZE
            y1 = row * CELL_SIZE

            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            # Draw blue rectangle
            canvas.create_rectangle(
                x1,
                y1,
                x2,
                y2,
                fill="light blue",
                outline="gray"
            )






dfs_button = tk.Button(

    window,

    text="Run DFS",

    command=run_dfs
)

dfs_button.pack()






# Show A* path
def run_astar():

    # Redraw original maze
    draw_maze()

    # Get path from A*
    path = astar(
        maze,
        start,
        goal
    )

    # Draw path
    for row, col in path:

        # Keep start and goal colors
        if (row, col) != start and (row, col) != goal:

            # Calculate coordinates
            x1 = col * CELL_SIZE
            y1 = row * CELL_SIZE

            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            # Draw path in orange
            canvas.create_rectangle(
                x1,
                y1,
                x2,
                y2,
                fill="orange",
                outline="gray"
            )



astar_button = tk.Button(
    window,

    text="Run A*",

    command=run_astar
)

astar_button.pack()
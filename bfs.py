# bfs.py

# Import deque
# deque is a special queue used in BFS
from collections import deque


# BFS function
def bfs(maze, start, goal):

    # Queue stores:
    # Current Position
    # Path taken so far

    queue = deque([
        (start, [start])
    ])

    # Remember visited cells
    visited = set()

    visited.add(start)

    # Possible movements

    directions = [

        # Right
        (0, 1),

        # Down
        (1, 0),

        # Left
        (0, -1),

        # Up
        (-1, 0)
    ]

    while queue:

        # Remove first item
        current, path = queue.popleft()

        # Goal reached
        if current == goal:
            return path

        # Check neighbours
        for dx, dy in directions:

            new_row = current[0] + dx
            new_col = current[1] + dy

            # Check boundaries
            if (
                0 <= new_row < len(maze)
                and
                0 <= new_col < len(maze[0])
            ):

                # Ignore walls
                if maze[new_row][new_col] != "X":

                    neighbour = (
                        new_row,
                        new_col
                    )

                    if neighbour not in visited:

                        visited.add(neighbour)

                        queue.append(
                            (
                                neighbour,
                                path + [neighbour]
                            )
                        )

    return []
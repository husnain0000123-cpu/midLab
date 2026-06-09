# dfs.py

# Create a DFS function
# It receives:
# maze  -> the maze grid
# start -> starting position
# goal  -> destination position
def dfs(maze, start, goal):

    # Create a stack
    # Stack follows:
    # Last In First Out (LIFO)
    #
    # Each item contains:
    # (current_position, path_so_far)
    stack = [
        (start, [start])
    ]

    # Create an empty set
    # Used to remember visited cells
    visited = set()

    # Mark starting cell as visited
    visited.add(start)

    # Define possible movements
    # Format:
    # (row_change, column_change)
    directions = [

        # Move Right
        (0, 1),

        # Move Down
        (1, 0),

        # Move Left
        (0, -1),

        # Move Up
        (-1, 0)
    ]

    # Continue while stack is not empty
    while stack:

        # Remove last item from stack
        # DFS always takes the newest item
        current, path = stack.pop()

        # Check if goal is reached
        if current == goal:

            # Return complete path
            return path

        # Check all possible directions
        for dx, dy in directions:

            # Calculate new row
            new_row = current[0] + dx

            # Calculate new column
            new_col = current[1] + dy

            # Check maze boundaries
            if (

                # Row must be inside maze
                0 <= new_row < len(maze)

                and

                # Column must be inside maze
                0 <= new_col < len(maze[0])

            ):

                # Ignore walls
                if maze[new_row][new_col] != "X":

                    # Create neighbour position
                    neighbour = (
                        new_row,
                        new_col
                    )

                    # Check if not already visited
                    if neighbour not in visited:

                        # Mark neighbour visited
                        visited.add(neighbour)

                        # Add neighbour to stack
                        stack.append(

                            (

                                # New position
                                neighbour,

                                # New path
                                path + [neighbour]

                            )

                        )

    # No path found
    return []
# astar.py

# Import heapq module
# heapq allows us to create a priority queue
import heapq


# Create A* function
# maze  -> maze grid
# start -> starting position
# goal  -> destination position
def astar(maze, start, goal):

    # Heuristic Function
    # Estimates distance from current node to goal
    def heuristic(a, b):

        # Manhattan Distance Formula
        # abs() returns positive value
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    # Create empty priority queue
    open_list = []

    # Add starting node into queue
    # Format:
    # (
    #   cost,
    #   current_position,
    #   path_so_far
    # )
    heapq.heappush(

        open_list,

        (
            0,          # Starting cost
            start,      # Starting position
            [start]     # Starting path
        )

    )

    # Create empty visited set
    visited = set()

    # Continue while queue contains nodes
    while open_list:

        # Remove node with smallest cost
        cost, current, path = heapq.heappop(
            open_list
        )

        # Check if goal reached
        if current == goal:

            # Return complete path
            return path

        # Skip node if already visited
        if current in visited:

            continue

        # Mark node visited
        visited.add(current)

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

        # Check every direction
        for dx, dy in directions:

            # Calculate new row
            new_row = current[0] + dx

            # Calculate new column
            new_col = current[1] + dy

            # Check boundaries
            if (

                # Row inside maze
                0 <= new_row < len(maze)

                and

                # Column inside maze
                0 <= new_col < len(maze[0])

            ):

                # Ignore walls
                if maze[new_row][new_col] != "X":

                    # Create neighbour coordinate
                    neighbour = (
                        new_row,
                        new_col
                    )

                    # Check if neighbour not visited
                    if neighbour not in visited:

                        # Calculate heuristic cost
                        new_cost = heuristic(
                            neighbour,
                            goal
                        )

                        # Add neighbour into priority queue
                        heapq.heappush(

                            open_list,

                            (

                                # Priority value
                                new_cost,

                                # New position
                                neighbour,

                                # Updated path
                                path + [neighbour]

                            )

                        )

    # Return empty list if no path found
    return []
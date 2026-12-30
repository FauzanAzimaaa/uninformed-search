# uninformed_search.py
# Created by Fauzan Azima on 30/12/2026

from maze_view import show_mazes

# The same maze as informed_search.py.
# "#" is a wall, "A" is the start and "B" is the goal.
# These symbols only describe the maze. The program draws it in color.
MAZE = [
    "##############",
    "# # # ###  #B#",
    "# # #   # ## #",
    "#   # #   ## #",
    "## ## # # ## #",
    "##    # #    #",
    "#### ## ######",
    "#A   ##      #",
    "##############",
]

# Change to True to see every step
SHOW_STEPS = False


def find(symbol):
    """Return the (row, col) of a symbol in the maze."""
    for row, line in enumerate(MAZE):
        if symbol in line:
            return (row, line.index(symbol))


START = find("A")
GOAL = find("B")

# There is no h(n) here: uninformed search has no idea how far away the goal is.


def remove_from_stack(frontier):
    """DFS: remove the newest node (last in, first out)."""
    return frontier.pop()


def remove_from_queue(frontier):
    """BFS: remove the oldest node (first in, first out)."""
    return frontier.pop(0)


def get_neighbors(state):
    """All positions next to this one that aren't walls."""
    row, col = state
    neighbors = [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]
    return [(r, c) for r, c in neighbors if MAZE[r][c] != "#"]


def search(remove_node):
    # Start with a frontier that contains the initial state
    frontier = [START]

    # Start with an empty explored set
    explored = set()
    steps = []  # only for the picture: a record of every step

    came_from = {START: None}

    # Repeat until the frontier is empty
    while frontier:
        # Remove a node from the frontier
        if SHOW_STEPS:
            print("  frontier:", frontier)

        waiting = list(frontier)
        node = remove_node(frontier)
        steps.append({"node": node, "frontier": waiting})

        if SHOW_STEPS:
            print("  remove:  ", node)

        # If the node is the goal, return the solution
        if node == GOAL:
            return build_path(came_from), steps

        # Add the node to the explored set
        explored.add(node)

        # Expand the node: add the resulting nodes to the frontier
        # if they aren't already in the frontier or the explored set
        for neighbor in get_neighbors(node):
            if neighbor not in frontier and neighbor not in explored:
                frontier.append(neighbor)
                came_from[neighbor] = node

    # The frontier is empty: no solution
    return None, steps


def build_path(came_from):
    """Walk back from the goal to the start."""
    path = []
    state = GOAL
    while state is not None:
        path.append(state)
        state = came_from[state]
    path.reverse()
    return path


def run(name, remove_node, rule):
    """Run one search, print its result and return it for the picture."""
    print(name)
    path, steps = search(remove_node)

    if path is None:
        print("  No solution")
    else:
        print("  Path cost:      ", len(path) - 1)
        print("  States explored:", len(steps) - 1)  # the goal itself is not counted

    print()
    return {"title": name, "rule": rule, "path": path, "steps": steps}


results = [
    run("DEPTH-FIRST SEARCH (DFS): stack, newest first", remove_from_stack, "stack"),
    run("BREADTH-FIRST SEARCH (BFS): queue, oldest first", remove_from_queue, "queue"),
]

show_mazes(MAZE, results)

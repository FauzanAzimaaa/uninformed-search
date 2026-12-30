# maze_view.py
# Created by Fauzan Azima on 30/12/2026

# Shows the search step by step for informed_search.py and uninformed_search.py.
# You don't need to understand this file to learn the search algorithms.
# Needs matplotlib: pip install matplotlib

import textwrap

import matplotlib.pyplot as plt
from matplotlib.patches import Patch

BORDER = "black"
GRID = "#8fc1dc"
WALL = "#24598a"
OPEN = "#FFFFFF"  # not discovered yet
FRONTIER = "#e3cdf7"
CURRENT = "#8a55d1"
EXPLORED = "#9fd0f5"
PATH = "#ffd34d"
START = "#94300f"
GOAL = "#1f8f50"

LEGEND = [
    (WALL, "Wall"),
    (OPEN, "Not found yet"),
    (FRONTIER, "In the frontier"),
    (CURRENT, "Removed now"),
    (EXPLORED, "Explored"),
    (PATH, "Final path"),
]


def show_mazes(maze, results, h=None):
    """Show the searches side by side. The arrow keys move through the steps.

    results: a list of dictionaries with "title", "rule", "path" and "steps".
    h: the heuristic function, only needed for informed search.
    """
    # Top row: the mazes. Bottom row: the information about each step.
    fig, axes = plt.subplots(
        2, len(results), figsize=(7 * len(results), 8.2), squeeze=False,
        gridspec_kw={"height_ratios": [4.2, 2.6]},
    )

    fig.legend(
        handles=[Patch(facecolor=color, edgecolor="gray", label=text) for color, text in LEGEND],
        loc="lower center",
        ncol=len(LEGEND),
        fontsize=11,
        frameon=False,
        bbox_to_anchor=(0.5, 0.06),
    )

    note = "(row, col): see the numbers on the frame   |   Big number: the order of exploration"
    if h is not None:
        note += "   |   Small number: h for Greedy, g+h for A*"
    else:
        note += "   |   old / new: who has waited longest / shortest"
    fig.text(0.5, 0.045, note, ha="center", fontsize=11)
    fig.text(
        0.5, 0.012, "Press  →  next step      ←  previous step      Home  start      End  solution",
        ha="center", fontsize=13, fontweight="bold",
    )
    fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.095, wspace=0.03, hspace=0.03)

    # Frame 0 is the start, then one frame per step, then the final path
    last_frame = max(len(result["steps"]) for result in results) + 1
    frame = 0

    def draw():
        for maze_ax, info_ax, result in zip(axes[0], axes[1], results):
            draw_maze(maze_ax, maze, result, frame, h)
            draw_info(info_ax, maze, result, frame, h)
        fig.canvas.draw_idle()

    def on_key(event):
        nonlocal frame
        if event.key == "right":
            frame = min(frame + 1, last_frame)
        elif event.key == "left":
            frame = max(frame - 1, 0)
        elif event.key == "home":
            frame = 0
        elif event.key == "end":
            frame = last_frame
        else:
            return
        draw()

    # Matplotlib uses these keys for its own shortcuts, so turn those off
    for shortcut in ["keymap.back", "keymap.forward", "keymap.home"]:
        plt.rcParams[shortcut] = []

    fig.canvas.mpl_connect("key_press_event", on_key)
    draw()
    plt.show()


def draw_maze(ax, maze, result, frame, h):
    """Draw one search at one frame."""
    steps = result["steps"]
    rule = result["rule"]
    finished = frame > len(steps)

    if frame == 0:
        step = steps[0]
        current = None
        explored = []
    elif finished:
        step = steps[-1]
        current = None
        explored = [s["node"] for s in steps]
    else:
        step = steps[frame - 1]
        current = step["node"]
        explored = [s["node"] for s in steps[:frame - 1]]

    frontier = step["frontier"]
    path = (result["path"] or []) if finished else []
    order_number = {state: number for number, state in enumerate(explored, start=1)}
    if current is not None:
        order_number[current] = frame

    ax.clear()

    for row, line in enumerate(maze):
        for col, symbol in enumerate(line):
            state = (row, col)

            if symbol == "#":
                # The outer edge is a black frame, and the walls inside are blue
                on_edge = row in (0, len(maze) - 1) or col in (0, len(line) - 1)
                ax.add_patch(plt.Rectangle(
                    (col, row), 1, 1, zorder=0 if on_edge else 1,
                    facecolor=BORDER if on_edge else WALL,
                    edgecolor=BORDER if on_edge else GRID,
                ))
                continue

            if symbol == "A":
                color = START
            elif symbol == "B":
                color = GOAL
            elif state == current:
                color = CURRENT
            elif state in path:
                color = PATH
            elif state in explored:
                color = EXPLORED
            elif state in frontier:
                color = FRONTIER
            else:
                color = OPEN
            ax.add_patch(plt.Rectangle((col, row), 1, 1, facecolor=color, edgecolor=GRID))

            # A and B keep their own color, so show "removed now" as a thick border
            if symbol in "AB" and state == current:
                ax.add_patch(plt.Rectangle((col + 0.05, row + 0.05), 0.9, 0.9, fill=False,
                                           edgecolor=CURRENT, linewidth=5))

            is_current = state == current and symbol == " "
            if symbol in "AB":
                ax.text(col + 0.5, row + 0.4, symbol, ha="center", va="center",
                        fontsize=18, fontweight="bold", color="white")
            elif state in order_number:
                ax.text(col + 0.5, row + 0.38, order_number[state], ha="center", va="center",
                        fontsize=13, color="white" if is_current else "black")

            ax.text(col + 0.93, row + 0.93, small_label(state, step, [] if finished else frontier, rule, h),
                    ha="right", va="bottom", fontsize=8.5,
                    color="white" if is_current or symbol in "AB" else "#333333")

    # Row and column numbers on the frame
    for row in range(1, len(maze) - 1):
        ax.text(0.5, row + 0.5, row, ha="center", va="center", fontsize=9, color="#b8c4d0")
    for col in range(1, len(maze[0]) - 1):
        ax.text(col + 0.5, 0.5, col, ha="center", va="center", fontsize=9, color="#b8c4d0")

    ax.set_title(f"{result['title']}\n{explain(result, step, frame, h)}", fontsize=13)
    ax.set_xlim(0, len(maze[0]))
    ax.set_ylim(len(maze), 0)
    ax.set_aspect("equal")
    ax.axis("off")


def draw_info(ax, maze, result, frame, h):
    """Write what the algorithm knows at this frame, in the order of the pseudocode."""
    ax.clear()
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(12, 0)  # measured in lines of text

    line = 0.7
    for label, items, max_lines in get_info(maze, result, frame, h):
        lines = wrap(items, max_lines)
        ax.text(0.03, line, label, va="center", fontsize=10.5, fontweight="bold")
        for text in lines:
            ax.text(0.29, line, text, va="center", fontsize=9.5, family="monospace")
            line += 1
        line += 0.25


def get_info(maze, result, frame, h):
    """Return the rows of the panel: (label, items, most lines allowed)."""
    steps = result["steps"]
    path = result["path"]
    rule = result["rule"]

    def name(state):
        symbol = maze[state[0]][state[1]]
        return symbol if symbol in "AB" else f"({state[0]},{state[1]})"

    def with_score(state, step):
        if rule == "greedy":
            return f"{name(state)} h={h(state)}"
        if rule == "a_star":
            g = step["g"][state]
            return f"{name(state)} {g}+{h(state)}={g + h(state)}"
        return name(state)

    def frontier_items(states, step):
        items = [with_score(state, step) for state in states] or ["empty"]
        if rule in ("stack", "queue") and len(states) > 1:
            items.append("(oldest to newest)")
        return items

    if frame == 0:
        return [
            ("1. Frontier", frontier_items(steps[0]["frontier"], steps[0]), 2),
            ("2. Remove", ["nothing yet"], 1),
            ("3. Explored set (0)", ["empty"], 3),
            ("4. Expand", ["nothing yet"], 2),
        ]

    if frame > len(steps):
        last = steps[-1]
        left = [state for state in last["frontier"] if state != last["node"]]
        # The goal is never added to the explored set
        explored = [s["node"] for s in steps if path is None or s is not last]
        solution = [name(state) for state in path] if path else ["none"]
        cost = f" (cost {len(path) - 1})" if path else ""
        return [
            (f"Solution{cost}", solution, 3),
            (f"Explored set ({len(explored)})", [name(state) for state in explored], 6),
            (f"Left in frontier ({len(left)})", frontier_items(left, last), 2),
        ]

    step = steps[frame - 1]
    node = step["node"]
    is_goal = path is not None and frame == len(steps)

    explored = [s["node"] for s in steps[:frame]]
    if is_goal:
        explored.pop()

    if h is not None:
        g = step["g"][node]
        removed = f"{name(node)}   g={g}  h={h(node)}  g+h={g + h(node)}"
    else:
        removed = f"{name(node)}   steps from A: {get_distances(steps)[node]}"

    if is_goal:
        expand = ["B is the goal, so stop here"]
    else:
        after = steps[frame] if frame < len(steps) else None
        expand = explain_neighbors(maze, step, after, explored, name)

    frontier = step["frontier"]
    return [
        (f"1. Frontier ({len(frontier)})", frontier_items(frontier, step), 2),
        ("2. Remove", [removed], 1),
        (f"3. Explored set ({len(explored)})", [name(state) for state in explored], 6),
        ("4. Expand", expand, 2),
    ]


def explain_neighbors(maze, step, after, explored, name):
    """Say what happens to every neighbor of the removed node."""
    row, col = step["node"]
    items = []

    for state in [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]:
        if maze[state[0]][state[1]] == "#":
            continue

        if state in explored:
            items.append(f"skip {name(state)}: explored")
        elif state not in step["frontier"]:
            items.append(f"ADD {name(state)}")
        elif after is not None and after.get("g", {}).get(state) != step.get("g", {}).get(state):
            items.append(f"UPDATE {name(state)}: cheaper")
        else:
            items.append(f"skip {name(state)}: in frontier")

    return items


def get_distances(steps):
    """Real number of steps from A to every state, along the route the search used."""
    distances = {steps[0]["node"]: 0}
    for step, after in zip(steps, steps[1:]):
        for state in after["frontier"]:
            if state not in distances:
                distances[state] = distances[step["node"]] + 1
    return distances


def wrap(items, max_lines):
    """Split the items over several lines. If they don't fit, keep the newest ones."""
    # Protect the spaces inside an item, so that an item is never cut in half
    # Long items, such as "(2,1) h=9", also get a comma between them
    separator = ",  " if any("=" in item or ":" in item for item in items) else "  "
    text = separator.join(item.replace(" ", "\u00a0") for item in items)
    lines = textwrap.wrap(text, width=60)
    if len(lines) > max_lines:
        lines = lines[-max_lines:]
        lines[0] = "... " + lines[0]
    return lines


def small_label(state, step, frontier, rule, h):
    """The small text in the corner of a square."""
    if rule == "greedy":
        return str(h(state))

    if rule == "a_star":
        # g is only known for the squares we have found
        return f"{step['g'][state]}+{h(state)}" if state in step["g"] else ""

    # Uninformed search only knows who has waited the longest
    if len(frontier) > 1:
        if state == frontier[0]:
            return "old"
        if state == frontier[-1]:
            return "new"
    return ""


def explain(result, step, frame, h):
    """One sentence about what happens in this frame."""
    steps = result["steps"]
    path = result["path"]

    if frame == 0:
        return "Start: the frontier contains only A"

    if frame > len(steps):
        if path is None:
            return f"The frontier is empty: no solution   |   States explored: {len(steps)}"
        return f"Path cost: {len(path) - 1}   |   States explored: {len(steps) - 1}"

    node = step["node"]
    rule = result["rule"]

    if path is not None and frame == len(steps):
        return f"Step {frame}: remove B. It is the goal, so stop!"
    if len(step["frontier"]) == 1:
        return f"Step {frame}: remove the only one in the frontier"
    if rule == "greedy":
        return f"Step {frame}: remove the lowest h = {h(node)}"
    if rule == "a_star":
        g = step["g"][node]
        return f"Step {frame}: remove the lowest g + h = {g} + {h(node)} = {g + h(node)}"
    if rule == "stack":
        return f"Step {frame}: remove the newest"
    return f"Step {frame}: remove the oldest"

<!-- README.md | Created by Fauzan Azima on 30/12/2026 -->
# Uninformed Search: DFS and BFS

A simple Python program that solves a maze with two **uninformed search** algorithms and shows every step side by side.

Uninformed search knows nothing about where the goal is. It only decides by the order in which squares were found.

![DFS and BFS solving the maze step by step](images/steps.gif)

## How to run

You need Python 3 and matplotlib.

```bash
pip install -r requirements.txt
python3 uninformed_search.py
```

A window opens. Click it once, then use the keyboard:

| Key | What it does |
|---|---|
| → | Next step |
| ← | Previous step |
| Home | Back to the start |
| End | Jump to the solution |

## The algorithms

| Algorithm | Frontier | Removes | How it moves |
|---|---|---|---|
| Depth-First Search (DFS) | Stack | The newest node | Follows one route as deep as it can, then comes back |
| Breadth-First Search (BFS) | Queue | The oldest node | Explores the closest squares first |

Both follow the same approach:

1. Start with a frontier that contains the initial state, and an empty explored set.
2. If the frontier is empty, there is no solution.
3. Remove a node from the frontier. **This is the only difference between DFS and BFS.**
4. If the node is the goal, return the solution.
5. Add the node to the explored set.
6. Expand the node: add its neighbors to the frontier if they aren't already in the frontier or the explored set.
7. Repeat from step 2.

## How to read the picture

![Step 18 of both searches](images/step.png)

| Color | Meaning |
|---|---|
| Dark blue | Wall |
| White | Not found yet |
| Light purple | In the frontier |
| Dark purple | Being removed from the frontier now |
| Light blue | Explored |
| Yellow | Final path |

The number in a square is the order of exploration. `old` and `new` mark the squares that have waited longest and shortest in the frontier. The panel below each maze lists the frontier, the removed node, the explored set and what happens to each neighbor.

## Result

![The final path found by both searches](images/result.png)

| Algorithm | Path cost | States explored |
|---|---|---|
| DFS | 23 | 23 |
| BFS | 23 | 46 |

This maze has only one route from A to B, so both find the same path. DFS explored fewer squares here because its order of directions happened to suit this maze. In a maze with several routes, BFS always finds the shortest one, while DFS may not.

## Use your own maze

Edit `MAZE` at the top of `uninformed_search.py`. Use `#` for walls and spaces for open squares, with one `A` and one `B`. Keep walls all around the edge.

## Files

| File | Purpose |
|---|---|
| `uninformed_search.py` | The maze and both algorithms |
| `maze_view.py` | Draws the maze and handles the keyboard |

## Related project

[informed-search](https://github.com/FauzanAzimaaa/informed-search) solves the same maze with Greedy Best-First Search and A*.

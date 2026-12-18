"""Shortest S-to-E path length for every maze in the input file.

Mazes are rectangular grids of '#', '.', 'S' and 'E', separated by
exactly one empty line, with no count line. Each maze is copied
into a padded byte grid (a one-cell wall border all round), so the
level-by-level BFS needs no bounds checks: neighbours are simply
index-1, index+1, index-stride and index+stride, and visited cells
are marked by overwriting them with '#'. The frontier is a plain
list swapped once per distance level.
"""

import glob
import os
import sys

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def shortest(rows):
    width = len(rows[0]) + 2
    border = b"#" * width
    grid = bytearray(border)
    for row in rows:
        grid += b"#" + row + b"#"
    grid += border
    start = grid.index(START)
    goal = grid.index(EXIT)
    grid[start] = WALL
    frontier = [start]
    distance = 0
    while frontier:
        distance += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            for nb in (cell - 1, cell + 1, cell - width, cell + width):
                if nb == goal:
                    return distance
                if grid[nb] != WALL:
                    grid[nb] = WALL
                    append(nb)
        frontier = nxt
    return -1  # frontier exhausted: E is walled off


def solve(data):
    answers = []
    rows = []
    for line in data.split(b"\n"):
        if line:
            rows.append(line.rstrip(b"\r"))
        elif rows:
            answers.append(str(shortest(rows)))
            rows = []
    if rows:
        answers.append(str(shortest(rows)))
    return "\n".join(answers) + ("\n" if answers else "")


def main():
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        src = inputs[0]
        stem = os.path.splitext(os.path.basename(src))[0]
        with open(src, "rb") as fh:
            answer = solve(fh.read())
        os.makedirs("/output", exist_ok=True)
        with open(f"/output/{stem}.out", "w", encoding="utf-8") as fh:
            fh.write(answer)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()

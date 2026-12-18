import os

# '#' and the row-separating LF both become wall (1); every open cell
# ('.', 'S', 'E') becomes 0. The LF then guards the left/right edges,
# so no move can wrap to the next row.
_TABLE = bytes(1 if i in (10, 35) else 0 for i in range(256))


def _distance(maze):
    nl = maze.find(b"\n")
    width = len(maze) if nl < 0 else nl
    stride = width + 1  # one LF (wall) after each row
    start = maze.find(b"S") + stride
    goal = maze.find(b"E") + stride
    # Padded grid: a wall row above and below; visited cells turn to 1.
    grid = bytearray(b"\x01" * stride)
    grid += maze.translate(_TABLE)
    grid += b"\x01" * stride
    grid[start] = 1
    grid[goal] = 2
    frontier = [start]
    dist = 0
    g = grid
    w = stride
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for p in frontier:
            q = p - 1
            v = g[q]
            if v == 0:
                g[q] = 1
                append(q)
            elif v == 2:
                return dist
            q = p + 1
            v = g[q]
            if v == 0:
                g[q] = 1
                append(q)
            elif v == 2:
                return dist
            q = p - w
            v = g[q]
            if v == 0:
                g[q] = 1
                append(q)
            elif v == 2:
                return dist
            q = p + w
            v = g[q]
            if v == 0:
                g[q] = 1
                append(q)
            elif v == 2:
                return dist
        frontier = nxt
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read().rstrip(b"\n")
    answers = [_distance(maze) for maze in data.split(b"\n\n")] if data else []
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(map(str, answers)) + ("\n" if answers else ""))


if __name__ == "__main__":
    main()

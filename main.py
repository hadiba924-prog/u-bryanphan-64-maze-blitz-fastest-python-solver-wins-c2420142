"""Fastest-Python maze solver for make.fun bounty
"64-Maze Blitz: Fastest Python Solver Wins".

Reads the batch from /input/<id>.in (the only file in /input) and writes the
answers to /output/<id>.out. Standard input/output are NOT used for answers.

Algorithm: bidirectional breadth-first search over a flat grid padded with
walls. The wall cells are pre-marked in a side array with one C-speed
bytes.translate, so the hot loop never does a bounds check or a wall check:
each neighbour costs one bytearray read and (usually) one compare.
Frontiers expand level by level, always the smaller level first, and the
search stops at the first meeting of the two frontiers, which is provably
the shortest path (see STRATEGY.md).
"""
import os

# translate table: '#' (35) -> 3 (blocked); every other byte -> 0 (unvisited)
_T = bytearray(256)
_T[35] = 3
_TABLE = bytes(_T)


def bfs(grid, width, start, end):
    """Shortest S->E distance on the padded grid, or -1 if unreachable."""
    side = bytearray(grid.translate(_TABLE))
    side[start] = 1
    side[end] = 2
    dist = [0] * len(grid)
    q_a = [start]  # frontier of side A (starts at S)
    q_b = [end]    # frontier of side B (starts at E)
    app_a = q_a.append
    app_b = q_b.append
    head_a = head_b = 0
    dist_a = dist_b = 0
    mark_a = 1
    mark_b = 2
    w = width
    while head_a < len(q_a) and head_b < len(q_b):
        end_a = len(q_a)
        nd = dist_a + 1
        app = app_a
        while head_a < end_a:
            u = q_a[head_a]
            head_a += 1
            v = u - 1
            sv = side[v]
            if sv == 0:
                side[v] = mark_a
                dist[v] = nd
                app(v)
            elif sv == mark_b:
                return nd + dist[v]
            v = u + 1
            sv = side[v]
            if sv == 0:
                side[v] = mark_a
                dist[v] = nd
                app(v)
            elif sv == mark_b:
                return nd + dist[v]
            v = u - w
            sv = side[v]
            if sv == 0:
                side[v] = mark_a
                dist[v] = nd
                app(v)
            elif sv == mark_b:
                return nd + dist[v]
            v = u + w
            sv = side[v]
            if sv == 0:
                side[v] = mark_a
                dist[v] = nd
                app(v)
            elif sv == mark_b:
                return nd + dist[v]
        dist_a = nd
        # Expand the smaller frontier next. When side A's next level holds a
        # single cell, side B's remaining level holds at least one, so no
        # swap can trigger and the size comparison is skipped.
        if len(q_a) - head_a > 1 and len(q_b) - head_b < len(q_a) - head_a:
            q_a, q_b = q_b, q_a
            app_a, app_b = app_b, app_a
            head_a, head_b = head_b, head_a
            dist_a, dist_b = dist_b, dist_a
            mark_a, mark_b = mark_b, mark_a
    return -1


def main():
    names = os.listdir("/input")
    # The grader mounts exactly one file; prefer the .in file explicitly so
    # the choice never depends on directory listing order.
    name = next((n for n in names if n.endswith(".in")), names[0])
    with open("/input/" + name, "rb") as f:
        data = f.read()
    cid = name[:-3] if name.endswith(".in") else name
    lines = data.split(b"\n")
    total = int(lines[0])
    pos = 1
    out = []
    for _ in range(total):
        r, c = map(int, lines[pos].split())
        pos += 1
        rows = lines[pos:pos + r]
        pos += r
        width = c + 2
        pad = b"#" * width
        grid = pad + b"".join(b"#" + row + b"#" for row in rows) + pad
        start = grid.find(b"S")
        end = grid.find(b"E")
        out.append(str(bfs(grid, width, start, end)))
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + cid + ".out", "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()

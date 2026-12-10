# 64-Maze Blitz — Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hadiba924-prog/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hadiba924-prog/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A Python 3.13 standard-library-only maze solver: bidirectional BFS over a flat, wall-padded grid, up to 64 mazes per batch, returning the fewest steps from `S` to `E` — or `-1` when no path exists. An unreachable exit is reported as `-1`, never as a crash or a blank line, so every maze in a batch always produces exactly one answer line.

## How it works

Two breadth-first searches grow toward each other at the same time, one starting at `S` and one at `E`, expanding level by level. After each level the search always continues from the smaller frontier, so the explored area stays as small as possible. The moment the two frontiers touch, the shortest path is known: both sides have expanded in whole levels, so the first meeting point gives the minimal step count, and the search stops right there instead of flooding the rest of the grid.

The grid itself is stored as a single flat `bytes` object with a one-cell wall border, so neighbours are simple index offsets (`-1`, `+1`, `-W`, `+W`) with no bounds checks. Walls are pre-marked in C with one `bytes.translate` call, queues are flat `list[int]` with a head pointer, and distances live in a single `list[int]` — no tuples, dicts, or sets anywhere in the hot loop. That is why the solver is fast: it visits far fewer cells than a one-ended BFS, and each visited cell costs almost nothing.

## Usage

The grader runs `main.py` once per test case. It reads `/input/<id>.in` and writes `/output/<id>.out`; stdin and stdout are not used. Each input file holds up to 64 mazes, and the output file holds one line per maze: the fewest steps from `S` to `E`, or `-1` if the exit cannot be reached.

## Layout

- `main.py` — the solver (Python 3.13, standard library only, no dependencies).
- `LICENSE` — MIT license.

## Performance

Bidirectional search beats both plain BFS and the kit's reference BFS on the practice, open-grid, and unreachable-pocket tests — the pocket tests are the most dramatic, because a one-cell pocket around `E` exhausts after a single level instead of flooding the whole grid. On single-corridor serpentines it runs about 16% slower than plain BFS (both frontiers walk the same corridor, so there is nothing to save), which is acceptable since serpentines are only one of the hidden test kinds. Across the benchmark cases the solver totals roughly 62 ms of solve time versus about 199 ms for plain BFS and 279 ms for the reference — around 4.5× faster than the reference overall, and 2.6× faster on the practice test. Whole runs, including interpreter start-up, take about 50 ms against the 0.75 s cap, leaving a comfortable margin on every hidden test kind.

## Correctness

All three public examples pass byte-for-byte, 210 generated stress mazes (random walls, perfect and braided mazes, serpentines with answers up to 6,728 steps, unreachable pockets, near-empty open grids, and 2×2 / 2×120 / 120×2 edge cases) match an independently written reference BFS with zero mismatches, and the output is deterministic — two runs of the practice test produce byte-identical output.

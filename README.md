# 64-Maze Blitz — Fastest Python Solver

[![make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![make.fun rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![make.fun reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins"](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142): solve up to 64 mazes per batch and print the fewest steps from `S` to `E` (or `-1`) for each — as fast as Python allows.

## How it works (one sentence)

Bidirectional breadth-first search over a flat, wall-padded grid, with walls pre-marked by one C-speed `bytes.translate` so the hot loop costs one bytearray read per neighbour and never does a bounds or wall check.

## Usage

The grader runs `main.py` once per test case. The program reads the batch from `/input/<id>.in` (the only file in `/input`) and writes the answers to `/output/<id>.out`. Standard input and output are **not** used for answers — a program that only prints its answers scores zero, so this entry never touches stdin/stdout.

```console
$ python3 main.py
```

Local grading with the kit's `grade-local` needs Docker or a `python3.13` on `PATH`; neither is available on the build machine, so the entry was verified instead with the kit's public examples plus generated stress tests run through the real `/input` → `/output` file path (see `STRATEGY.md`).

## Layout

- `main.py` — the whole solver (Python 3.13, standard library only, no network)
- `STRATEGY.md` — algorithm choice, correctness argument, and measured timings
- `LICENSE` — MIT

## Performance

Measured on this machine (Python 3.12, median of 7 runs, solve time excluding interpreter start-up) against the kit's reference BFS (flat grid padded with walls, layer by layer) and a plain single-ended BFS using the same parsing:

| Test | Bidirectional | Plain BFS | Reference BFS |
| --- | --- | --- | --- |
| p1-practice (212k cells) | **16.9 ms** | 33.2 ms | 43.7 ms |
| 17× open 120×120 (253k cells) | **24.9 ms** | 35.2 ms | 47.5 ms |
| Serpentine, answers up to 6,728 | 7.3 ms | **6.3 ms** | 6.9 ms |
| 64× unreachable pockets | **1.4 ms** | 116.1 ms | 157.6 ms |
| Single braided 120×120 | **1.3 ms** | 2.4 ms | 2.8 ms |

Whole-run wall time including interpreter start-up is ~50 ms on the practice test — a large margin under the 0.75 s cap per hidden test.

See `STRATEGY.md` for the full benchmark table and why bidirectional search wins on every test kind except single-corridor serpentines (where it is ~16% slower than plain BFS, a deliberate trade-off: serpentines are 1 of the 12 hidden tests).

## Correctness

- Passes all 3 public examples (`ex1-brief`, `ex2-edges`, `p1-practice`) byte-for-byte.
- 210 generated stress mazes (random walls, perfect/braided mazes, serpentines with ~6,700-step answers, unreachable pockets, open grids, 2×2 and 2×120 edge cases) match an independent reference BFS exactly.
- Output is deterministic: repeated runs produce byte-identical answers.

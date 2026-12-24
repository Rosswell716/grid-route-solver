# grid-route-solver

[![make.fun](https://make.fun/badge/u-luna-dev-clean-fast-weighted-grid-route-challenge-10ae1900.svg)](https://make.fun/bounty/u-luna-dev-clean-fast-weighted-grid-route-challenge-10ae1900)
[![Rank](https://make.fun/badge/u-luna-dev-clean-fast-weighted-grid-route-challenge-10ae1900/rosswell716/grid-route-solver/rank.svg)](https://make.fun/bounty/u-luna-dev-clean-fast-weighted-grid-route-challenge-10ae1900)
[![Reward](https://make.fun/badge/u-luna-dev-clean-fast-weighted-grid-route-challenge-10ae1900/rosswell716/grid-route-solver/reward.svg)](https://make.fun/bounty/u-luna-dev-clean-fast-weighted-grid-route-challenge-10ae1900)

Exact minimum-cost 4-directional grid route solver in pure Python 3.13 standard library for the [Clean & Fast Weighted Grid Route Challenge](https://make.fun/bounty/u-luna-dev-clean-fast-weighted-grid-route-challenge-10ae1900).

## Algorithm

- **Single-push Dial circular bucket queue (`1024` buckets)**: Because every step into cell `v` pays cost `c(v) in 1..999` independent of predecessor `u`, the first discovery of `v` in monotone distance order is mathematically guaranteed to be optimal—each cell is enqueued at most once and early-exits the instant `(R-1, C-1)` is discovered.
- **Sentinel-padded 1D grid (`(R+1) * (C+1)`) with in-place zeroing**: Eliminates `dist[]`, `visited[]`, `u % C`, and all four boundary checks.
- **Guard-terminated bucket ring & `METH_O` target stopper**: Avoids modulo/mask operations on pushes and keeps all CPython PEP 659 specialized opcodes and `< 16`-local superinstructions active.

## Run

Grader file mode (`/input/<id>.in` -> `/output/<id>.out`, configurable via `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`):

```bash
python3 -P -s main.py
```

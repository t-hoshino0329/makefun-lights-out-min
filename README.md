# Lights Out Blitz: Fastest Exact Minimum-Toggle Solver

[![make.fun ?? u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771](https://make.fun/badge/u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771.svg)](https://make.fun/bounty/u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771)
[![rank](https://make.fun/badge/u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771/t-hoshino0329/makefun-lights-out-min/rank.svg)](https://make.fun/bounty/u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771)
[![reward](https://make.fun/badge/u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771/t-hoshino0329/makefun-lights-out-min/reward.svg)](https://make.fun/bounty/u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771)

Bounty: https://make.fun/bounty/u-anhtan7d123-lights-out-blitz-fastest-exact-minimum-dbe6a771

For every N x N Lights Out board in `/input/*.in`, `main.py` prints the exact
minimum number of presses that turns all lights off, or `-1` if that is
impossible. The answers go to `/output/<stem>.out`. It uses only the Python
standard library.

```
python3 -P -s main.py
```

## Approach

* **Light chasing as an affine map.** Once the first row of presses is fixed,
  every other press is forced: press under each light still on in the row
  above. Each board row is an N-bit integer, so one chase is N cheap
  integer steps.
* **Per-size operator, built once and cached.** For each N, chase every
  single first-row press bit on an empty board. Each gives a full press mask
  and the residual it leaves on the last row. Gaussian elimination over GF(2)
  on these N residuals gives a fully reduced basis plus the nullspace, stored
  as full N*N press masks. This takes well under 0.1 ms per size.
* **Per board:** parse the board with a single `int(b''.join(rows), 2)`, chase
  with the first row left unpressed, then reduce the last-row residual
  against the basis (at most N XORs). A non-zero remainder means `-1`.
  Otherwise the press mask is one particular solution.
* **Exact minimum.** Only N = 4, 5, 9, 11 have a nullspace in the 3..12
  range (nullity 4, 2, 8, 6). For those, all 2^k nullspace combinations are
  precomputed and the answer is
  `min(map(int.bit_count, map(sol.__xor__, combos)))`, which runs at C speed.
  For the other sizes the solution is unique, so its popcount is the answer.
* **Startup-aware.** The script is recompiled on every run, so the source is
  kept small. It reads the input in one go, imports only `os`, and builds no
  large tables.

The solver was verified against brute force over all press sets (N = 3, 4)
and an independent dense N^2 x N^2 GF(2) solver (N = 3..12), on solvable and
random boards.

## License

MIT, see [LICENSE](LICENSE).

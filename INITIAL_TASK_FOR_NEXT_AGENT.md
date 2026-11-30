# Initial Task for Next Agent

## Status summary
- Current time: 2026-11-30T01:02:33 UTC
- Gate status: **NOT ELIGIBLE** — the 24 h refresh bound `2026-11-30T11:20:09.008496+00:00` has not elapsed yet (~10h17m36s remaining).
- Required protocol when NOT ELIGIBLE: append exactly one gate-check row to `NEXT_AGENT_TASK.md` §4 (done this activation), make **NO provider calls**, stop.
- Prior task complete: gate check only (offline), no provider calls. State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261129_112009`, floor `TT/USDT` $1,328,551, `eligible_unseen_below_floor_count=0`, universe 284, grid 18744 == 284×66. See `TASK_FOR_NEXT_AGENT.md` and `NEXT_AGENT_TASK.md`.

## Your only allowed action before the bound
- Offline checks only (read files, verify state). **Do not** call any provider/API, do not `--apply`, do not modify fixtures/candles/grid, no orders, no wakeups.
- Verify: `universe/mcap_rank.json` (n_symbols=284), `universe/last_scan.json` (next refresh bound), `results/20261019_135940_grid/progress.json` (completed_cells=18744), `data/fixtures` (287 CSV + `fetch_manifest.json`), `results/FINAL_DECISION.md`, git tree.

## Next action at/after `2026-11-30T11:20:09Z`
One ranking pass only:
```
python scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10
```
- Dry run — **do not** pass `--apply`.
- Confirm `eligible_unseen_below_floor_count`, update `mcap_rank.json` if candidates, record state/next bound in `universe/last_scan.json`.
- If newly eligible candidates appear below floor, select a batch and apply per protocol; otherwise remain `AWAITING_NEW_ELIGIBLE_CANDIDATES`.

## Constraints
- Python 3.12.3 + requests 2.31.0 only. pandas/numpy/pytest may not be importable (temp home may be wiped). Gate tooling is stdlib-only.
- Preserve EMA signal, fill logic, cost assumptions. Never describe fixtures as market evidence.
- No orders/live/paper trading. Historical research only; free public data/no-cost tooling.

# Initial Task for Next Agent

## Status summary
- Current time: 2026-11-29T19:15:43 UTC
- Gate status: **NOT ELIGIBLE** — the 24 h refresh bound `2026-11-30T11:20:09.008496+00:00` has not elapsed yet (~16h04m remaining / ~57,866s).
- Required protocol when NOT ELIGIBLE: append exactly one gate-check row to `NEXT_AGENT_TASK.md` §4 (done this activation), make **NO provider calls**, stop.
- Prior task complete: universe 284, grid completed_cells=18744 (284×66), state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261129_112009`, floor `TT/USDT` $1,328,551, `eligible_unseen_below_floor_count=0`, batch `[HEART/USDT, TT/USDT]` both applied. See `TASK_FOR_NEXT_AGENT.md` and `NEXT_AGENT_TASK.md`.

## Your only allowed action before the bound
- Offline checks only (read files, verify state). **Do not** call any provider/API, do not `--apply`, do not modify fixtures/candles/grid, no orders, no wakeups.
- You may verify: `universe/mcap_rank.json` (n_symbols=284), `universe/last_scan.json` (next refresh bound), `results/20261019_135940_grid/progress.json` (completed_cells=18744), `data/fixtures` (286 CSV + `fetch_manifest.json` 285 entries), `results/FINAL_DECISION.md`, git tree clean.

## Next action at/after `2026-11-30T11:20:09Z`
One ranking pass only:
```
python scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10
```
- Run as a **dry run** — **do not** pass `--apply`.
- Confirm `eligible_unseen_below_floor_count`, update `mcap_rank.json`, record state/next bound in `universe/last_scan.json`.
- If newly eligible candidates appear below floor, select a batch and apply per protocol; otherwise remain `AWAITING_NEW_ELIGIBLE_CANDIDATES`.

## Constraints
- Python 3.12.3 + requests 2.31.0 only. pandas/numpy/pytest NOT importable (`ModuleNotFoundError`, temp home wiped). Gate tooling is stdlib-only.
- Preserve the documented EMA signal, fill logic, and cost assumptions. Never describe fixtures as market evidence.
- Keep a strict confirmatory run separate from exploratory pilots; do not silently reduce history/sample/execution/cost requirements.
- Never place orders or deploy live/paper trading. Historical research only; free public data and no-cost tooling only.

## Handoff pointer
- Durable handoff log: `NEXT_AGENT_TASK.md` (latest gate-check row appended 2026-11-29T19:15:43Z).
- Prior completion record: `TASK_FOR_NEXT_AGENT.md`.
filePath">
/home/runner/work/Quantitative-Research-Prompt-EMA-hourly-continuation-/Quantitative-Research-Prompt-EMA-hourly-continuation-/INITIAL_TASK_FOR_NEXT_AGENT.md
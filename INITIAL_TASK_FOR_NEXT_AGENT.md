# Initial Task for Next Agent — EMA Hourly Continuation

Status at 2026-12-08T22:39Z (now < gate bound 2026-12-09T09:02:55.832538Z, ~10h23m remaining): OFFLINE-ONLY. No provider calls, no --apply.

## In-flight
- Grid run `results/20261022_134500_grid` resumed in background (pid 21426 / bgp_257e400e9001xpIjV61j9Yvc5R):
  `PYTHONPATH=. python3 scripts/run_grid.py --resume results/20261022_134500_grid --n 332 --max-cells 660`
  It finishes the last 62 cells within symbols 0-331 (DRIFT/USDT P8_34 .. P144_200 area). Expected ~10 min.
  Ground truth (progress.json, flushed 22:36Z): 21,850 / 22,902 cells (347 covered symbols x 66 pairs), next_cell DRIFT/USDT P8_34, stopped=true (max_cells_reached), all_symbols_processed=false.
  ~1,052 cells remain across the covered universe; symbols 332-346 (up to index 346, e.g. NAVX/SD/STORJ/TOKEN) still need a --n 347+ resume after this batch.
- Tests: `PYTHONPATH=. python3 -m pytest tests/ -q` -> 273 passed, 0 failed.
- Universe state: AWAITING_NEW_ELIGIBLE_CANDIDATES (universe/last_scan.json). Snapshot mcap_snapshot_20261208_090255 (2500 entries, 25/25 pages, coverage reaches below floor). eligible_unseen_below_floor_count=0. Floor NUM/USDT $1,225,202. next_eligible_refresh_at = 2026-12-09T09:02:55.832538Z.

## Next agent tasks (in order)
1. Confirm the background grid job finished: check `results/20261022_134500_grid/progress.json`. If the --n 332 slice is done (all_symbols_processed=true for the slice, or no remaining cells in it) but cells remain across the covered universe (next_cell present with symbol index >= 332), resume: `PYTHONPATH=. python3 scripts/run_grid.py --resume results/20261022_134500_grid --n 347 --max-cells 660` (raise --n as needed to cover next_cell's symbol index). Repeat until the covered 347-symbol universe is exhausted (all_symbols_processed=true). Do NOT use --apply.
2. Until the gate bound (2026-12-09T09:02:55Z): offline-only. Do not call any provider. Optionally re-run tests (expect 273 passed).
3. At/after the bound: run exactly once `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply). Record snapshot id, coverage, floor, eligible_unseen. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1 (append the next market-cap batch below the floor, update mcap_rank.json), then resume grid with the new n, max-cells 660. Else state stays AWAITING_NEW_ELIGIBLE_CANDIDATES; resume grid with current n.
4. Append one gate-check row to NEXT_AGENT_TASK.md (grid progress, bound remaining, state) and update this file. Preserve all negative results: all processed cells have net PF < 1 (max ~0.85); no credible candidates.

## Validation commands
- `python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['stopped'], p['all_symbols_processed'])"`
- `python3 -c "import json; s=json.load(open('universe/last_scan.json')); print(s['state'], s['eligible_unseen_below_floor_count'], s['next_eligible_refresh_at'])"`
- `python3 -c "import json; m=json.load(open('universe/mcap_rank.json')); print(m['n_symbols'], m['snapshot_id'], m['updated_at'])"`
- Confirm no provider calls were made before the bound.

# Initial Task for Next Agent — EMA Hourly Continuation

## Current state (authoritative, on disk)
- Gate: NOT eligible. 24 h refresh bound `2026-12-09T09:02:55.832538+00:00` has not elapsed (now 2026-12-08T21:23Z, ~11h40m remaining). Offline-only until the bound elapses; do NOT call the provider, do NOT use --apply.
- Dependencies resolved: numpy, pandas, pytest are installed (were missing; grid/tests now run).
- last_scan.json: state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261208_090255` (CoinGecko, 2500 entries, 25/25 pages), coverage reaches below floor, floor NUM/USDT $1,225,202, eligible_unseen=0, batch_selected=[], next_eligible_refresh_at `2026-12-09T09:02:55.832538+00:00`.
- universe/mcap_rank.json: 361 symbols, applied snapshot `mcap_snapshot_20261207_021914`.
- Grid `results/20261022_134500_grid/`: 20,530/20,922 cells complete (317 covered symbols), next cell `LRC/USDT P8_34`, 392 cells remain, last run stopped at `max_cells_reached`.
- Fixtures: 372 files in data/fixtures.
- Tests: `PYTHONPATH=. python3 -m pytest tests/ -q` → 273 passed, 0 failed (ran 2026-12-08T21:xxZ).
- All processed cells net PF < 1 (max seen ~0.85); no credible candidates. Negative results preserved. Net-of-costs only (10 bps taker + 2 bps slippage per side).

## What to do
1. Wait until `2026-12-09T09:02:55.832538+00:00` elapses. Until then: offline-only, one gate-check row max per activation, no provider calls.
2. (Optional, allowed before the bound — no provider call) Resume the current grid batch if cells remain:
   `PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n 317 --max-cells 660`
3. At the bound, run exactly once:
   `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply)
   Record snapshot id, coverage, floor, eligible_unseen count, new bound.
4. If eligible_unseen > 0 and coverage reaches below the floor: expand per PROMPT.md §2.1 (append next batch in market-cap descending order), update mcap_rank.json with --apply, then resume grid:
   `PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n <new_n> --max-cells 660`
   Continue until all cells processed (full grid: covered_symbols × 66 EMA pairs).
5. If eligible_unseen == 0 (expected): state stays `AWAITING_NEW_ELIGIBLE_CANDIDATES`; next refresh 24 h later. Resume grid batch in the meantime if cells remain:
   `PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n 317 --max-cells 660`
6. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect ~273 passed, 0 failed). Preserve negative results.
7. Append exactly one gate-check row to NEXT_AGENT_TASK.md per activation. Update this file (INITIAL_TASK_FOR_NEXT_AGENT.md) with the new bound and grid progress after each activation.

## Validation commands
- Gate: `PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"`
- Grid progress: read `results/20261022_134500_grid/progress.json`
- Universe state: read `universe/last_scan.json` and `universe/mcap_rank.json`

## Policy reminders
- Market-cap descending order only; never reorder by volume/sector.
- Full EMA grid per symbol (66 pairs: P in {8, 12, 20, 21, 26, 34, 50, 55, 89, 100, 144, 200}, P_fast < P_slow); no early stopping.
- Net-of-costs only (10 bps taker + 2 bps slippage per side). Report gross and net.
- 24 h refresh bound (PROMPT.md §2.1.5): at most one ranking pass per 24 h while awaiting candidates.
- Preserve all negative/blocked results; never claim edge without auditable net-of-cost results.

EOF

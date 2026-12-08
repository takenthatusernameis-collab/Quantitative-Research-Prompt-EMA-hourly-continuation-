# Initial Task for Next Agent — EMA Hourly Continuation

## Current state (authoritative, on disk)
- Gate: NOT eligible. 24 h refresh bound `2026-12-09T09:02:55.832538+00:00` has not elapsed (now ~2026-12-08T20:46Z, ~12h16m remaining). Offline-only until the bound elapses; do NOT call the provider, do NOT use --apply.
- last_scan.json: state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261208_090255` (CoinGecko, 2500 entries, 25/25 pages), coverage reaches below floor, floor NUM/USDT $1,225,202, eligible_unseen=0, batch_selected=[].
- universe/mcap_rank.json: 361 symbols, applied snapshot `mcap_snapshot_20261207_021914`.
- Grid `results/20261022_134500_grid/`: 19870/24024 cells complete (~4,154 remaining), next cell F/USDT (8, 34), 302 symbols in grid.
- Fixtures: 372 files in data/fixtures.
- All processed symbols so far show negative net PF; no credible candidates expected. Preserve negative results. Net-of-costs only.

## What to do
1. Wait until `2026-12-09T09:02:55.832538+00:00` elapses. Until then: offline-only, one gate-check row max per activation, no provider calls.
2. At the bound, run exactly once:
   `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply)
   Record snapshot id, coverage, floor, eligible_unseen count, new bound.
3. If eligible_unseen > 0 and coverage reaches below the floor: expand per PROMPT.md §2.1 (append next batch in market-cap descending order), update mcap_rank.json with --apply, then resume grid:
   `PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n <new_n> --max-cells 660`
   Continue until 24,024/24,024 cells (full grid: n_symbols × 66 EMA pairs).
4. If eligible_unseen == 0 (expected): state stays AWAITING_NEW_ELIGIBLE_CANDIDATES; next refresh 24 h later. Resume grid batch in the meantime if cells remain:
   `PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n 361 --max-cells 660`
5. Append exactly one gate-check row to NEXT_AGENT_TASK.md per activation. Update this file (INITIAL_TASK_FOR_NEXT_AGENT.md) with the new bound and grid progress after each activation.

## Validation commands
- Gate: `PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"`
- Grid progress: read `results/20261022_134500_grid/progress.json`
- Universe state: read `universe/last_scan.json` and `universe/mcap_rank.json`

## Policy reminders
- Market-cap descending order only; never reorder by volume/sector.
- Full EMA grid per symbol (66 pairs, P_fast < P_slow from {8,12,20,21,26,34,50,55,89,100,144,200}); no early stopping.
- Net-of-costs only (10 bps taker + 2 bps slippage per side). Report gross and net.
- 24 h refresh bound (PROMPT.md §2.1.5): at most one ranking pass per 24 h while awaiting candidates.
- Preserve all negative/blocked results; never claim edge without auditable net-of-cost results.

EOF

## Update 2026-12-08T20:52Z
Environment blocker: numpy/pandas/pytest unavailable in default python and miniconda; grid/tests cannot run. Resolve dependencies before resuming grid (n=302, max-cells=660) or tests (expect 248 passed/1 pre-existing clock failure). Gate remains offline until 2026-12-09T09:02:55.832538Z.

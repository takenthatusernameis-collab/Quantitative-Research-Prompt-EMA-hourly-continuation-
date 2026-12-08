# Initial Task for Next Agent

This cycle (2026-12-08T22:18Z): resumed grid batch `--n 332 --max-cells 660` from 21,190/21,912 cells (next HMSTR/USDT P8_34, ~722 cells remain) in background pid 19616 (bgp_257c1c069001BQynMXJPA3d1G4); tests 273 passed, 0 failed. now < bound → offline-only, no provider calls, no --apply.

1. If now < 2026-12-09T09:02:55.832538+00:00: offline-only. Check background grid progress via `results/20261022_134500_grid/progress.json` (and pid 19616 / bgp_257c1c069001BQynMXJPA3d1G4); if batch finished (`stopped=true`) and cells remain, resume grid: `PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n 332 --max-cells 660`. Append one gate-check row to NEXT_AGENT_TASK.md. Update this file.
2. If now >= bound: run exactly once `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply). Record snapshot id, coverage, floor, eligible_unseen, new bound. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1, apply mcap_rank.json, resume grid with new n, max-cells 660. Else state stays AWAITING; resume grid with current n.
3. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect 273 passed). Preserve negative results.

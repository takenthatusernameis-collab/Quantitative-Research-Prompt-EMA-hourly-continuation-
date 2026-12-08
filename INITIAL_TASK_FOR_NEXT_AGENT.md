# Initial Task for Next Agent

1. Wait for the 24h universe refresh bound to elapse: 2026-12-09T09:02:55.832538Z (do not call provider before then).
2. Let the in-flight grid batch finish (PID 10934, `--n 317 --max-cells 660`); check `results/20261022_134500_grid/progress.json` for completion.
3. Run exactly once: `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply).
4. If `eligible_unseen_below_floor_count > 0` and coverage reaches below floor: expand universe per PROMPT.md §2.1, then resume grid with new n.
5. Else: state stays AWAITING_NEW_ELIGIBLE_CANDIDATES; resume grid batch `--n 317 --max-cells 660` (or current covered count).
6. Preserve negative results; no credible candidates expected. Update NEXT_AGENT_TASK.md gate-check row with evidence.
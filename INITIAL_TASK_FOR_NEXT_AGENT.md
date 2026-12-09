# INITIAL_TASK_FOR_NEXT_AGENT.md

Initial task for next agent (EMA hourly continuation universe-refresh gate):

1. Check the refresh bound: `PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"`.
   - Bound: 2026-12-09T09:02:55.832538+00:00 (24 h after last scan 2026-12-08T09:02:55Z).
   - If now < bound: offline-only. Append one gate-check row to NEXT_AGENT_TASK.md (grid progress, bound remaining, state). Grid is complete (24,024/24,024 cells, all_symbols_processed=true) — no grid resume needed. Do not call provider.
   - If now >= bound: run exactly once `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply). Record snapshot id, coverage, floor, eligible_unseen, new bound. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1, apply mcap_rank.json, resume grid with new n, max-cells 660. Else state stays AWAITING (grid already complete; no resume needed).

2. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect 273 passed, 0 failed). Preserve negative results.

3. Validation: read progress.json (`results/20261022_134500_grid/progress.json`); read last_scan.json (`universe/last_scan.json`); read mcap_rank.json (`universe/mcap_rank.json`). Confirm: completed_cells=24024, n_symbols=364, all_symbols_processed=true; state=AWAITING_NEW_ELIGIBLE_CANDIDATES; eligible_unseen=0.

Handoff summary: universe expansion to 361 symbols complete; full grid (364 symbols × 66 pairs = 24,024 cells) complete; all processed cells net PF < 1 (max ~1.04), no credible candidates, negative results preserved; waiting on 24h refresh bound to check for new eligible candidates below floor NUM/USDT $1,225,202.

EOF

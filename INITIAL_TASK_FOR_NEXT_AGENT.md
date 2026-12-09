# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Handoff updated:** 2026-12-09T18:56Z (offline gate re-check completed; bound not elapsed). Read `README.md`, `AGENTS.md`, `PROMPT.md` (§2.1.2, §2.1.5), `NEXT_AGENT_TASK.md`, `universe/last_scan.json` and `universe/mcap_rank.json` first.

## 1. Status at handoff

- **Gate:** bound `2026-12-10T09:29:08.594146+00:00` NOT elapsed (~14h33m remaining at handoff). Offline-only until elapsed. No provider calls, no --apply.
- **Grid:** 24,222/24,288 completed cells; all_symbols_processed=true; 365 symbols; no resume needed.
- **Tests:** pytest not available in this environment; last verified 273 passed, 0 failed (2026-12-09T10:46Z).
- **State:** AWAITING_NEW_ELIGIBLE_CANDIDATES. eligible_unseen=0; coverage_reaches_below_floor=true; floor CERE/USDT $1,189,994.
- All processed cells net PF < 1 (max ~1.04); no credible candidates. Negative results preserved.

## 2. Your task (measurable, one item)

1. If now < 2026-12-10T09:29:08.594146+00:00: offline-only. Append one gate-check row to NEXT_AGENT_TASK.md (grid progress, bound remaining, state). Grid is complete — no grid resume needed. Do not call provider. Update this file.
2. If now >= bound: run exactly once `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`). Record snapshot id, coverage, floor, eligible_unseen, new bound. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1, apply mcap_rank.json, resume grid with new n, max-cells 660. Else state stays AWAITING (grid already complete; no resume needed).
3. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect 273 passed, 0 failed). Preserve negative results.

Validation: `PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"`; read progress.json; read last_scan.json and mcap_rank.json.

# TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

Gate NOT ELIGIBLE until 2026-12-08T02:02:28.986675+00:00. Offline check only; do not make provider calls until bound elapses. Append exactly one gate-check row to NEXT_AGENT_TASK.md per activation. When eligible, run exactly one pass: `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply), record snapshot id, coverage, floor, eligible_unseen count, new bound. Then follow INITIAL_TASK_FOR_NEXT_AGENT.md steps 4-5.

This session (2026-12-08T00:15Z): offline gate check completed. `gate_status` → eligible=false, bound `2026-12-08T02:02:28.986675+00:00` not elapsed (~1h47m06s remaining). One gate-check row appended to NEXT_AGENT_TASK.md. No provider calls, no apply, no fixtures/candles, no grid rerun, no orders, no wakeups. Remaining ~1h47m06s inside the bound — repeated activations stay strictly offline, one row each, nothing else.

State: AWAITING_NEW_ELIGIBLE_CANDIDATES, snapshot mcap_snapshot_20261207_020228, floor IO/USDT $31,026,751, eligible_unseen_below_floor_count=0, batch_selected=[], universe 286, grid 18876/18876 complete, 0 blocked, 289 fixtures. Env: requests 2.31.0, python 3.12.3; pandas/numpy/pytest NOT importable (temp home wiped).

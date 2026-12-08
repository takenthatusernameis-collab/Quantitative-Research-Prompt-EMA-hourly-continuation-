# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Updated:** 2026-12-08T00:00:53Z
**State:** AWAITING_NEW_ELIGIBLE_CANDIDATES
**Snapshot:** mcap_snapshot_20261207_020228 (5 pages, 500 entries, lowest rank 500 / $30,869,768)
**Expansion floor:** IO/USDT $31,026,751
**Eligible unseen below floor:** 0
**Universe:** 286 symbols, grid 18876/18876 complete (286×66), 0 blocked, 289 fixtures
**Next eligible refresh bound:** 2026-12-08T02:02:28.986675+00:00 (~2h01m36s / 7296s remaining)
**Env:** requests 2.31.0 / python 3.12.3 only; pandas/numpy/pytest NOT importable (temp home wiped). Gate tooling is stdlib-only.

**This session (2026-12-08T00:00Z):** offline gate check completed. `gate_status` → eligible=false, bound `2026-12-08T02:02:28.986675+00:00` not elapsed (~2h01m36s remaining). Cross-checked vs independent UTC (`date -u`=Tue Dec 8 00:00:38 UTC 2026, `datetime.now(timezone.utc)`=2026-12-08T00:00:53.065583+00:00). Exactly one gate-check row appended to NEXT_AGENT_TASK.md. No provider calls, no apply, no fixtures/candles, no grid rerun, no orders, no wakeups.

## Your task (one measurable task)

1. Offline first: read `NEXT_AGENT_TASK.md` and `universe/last_scan.json`. Recompute eligibility from `next_eligible_refresh_at` with `scripts/refresh_gate.py:gate_status` vs independent UTC (`date -u`, `datetime.now(timezone.utc)`); never guess.
2. If NOT eligible (expected until 2026-12-08T02:02:28Z): make no provider calls. Append exactly one gate-check row to the log in `NEXT_AGENT_TASK.md`, then stop. Do not schedule wakeups.
3. If eligible: run exactly one pass `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`). Record snapshot id, coverage, floor, `eligible_unseen_below_floor_count`, new bound.
4. If that pass yields a batch: apply through fetch → fixtures → grid → state → log; new symbols only; full 66-pair grid; acceptance `completed_cells == universe_n * 66`. Requires pandas installed (reinstall if missing).
5. Never: rerun existing grid cells, re-fetch fixtures, fetch candles unnecessarily, place orders, change EMA signal/fill/cost assumptions, blur confirmatory vs exploratory. Preserve `results/FINAL_DECISION.md`. Historical research only; free public data/no-cost tooling.

No orders. No wakeups. No provider calls while not eligible.

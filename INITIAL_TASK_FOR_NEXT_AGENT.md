# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Generated:** 2026-11-29T11:20:09Z

## Current State Summary

- **Gate status:** ELIGIBLE pass completed (no --apply); state now `EXPANSION_AVAILABLE`
- **Snapshot:** `mcap_snapshot_20261129_112009` (25/25 pages, 2500 entries, lowest rank 2500 / $1,316,104, `coverage_reaches_below_floor=true`)
- **Expansion floor:** `NUM/USDT` $1,381,779 (lowest included mcap)
- **Eligible unseen below floor:** 2
- **New batch (2):** HEART (Humans.ai, $1,371,115), TT (ThunderCore, $1,328,551)
- **Universe:** 282 symbols (BTC/USDT through SHR/USDT) — unchanged until apply
- **Grid:** 18,612 completed cells (282 × 66)
- **Next eligible refresh:** 2026-11-30T11:20:09.008496+00:00
- **Environment:** python 3.12.3 + requests 2.31.0 only — pandas/numpy/pytest NOT importable (temp home wiped); gate tooling stdlib-only
- **Git tree:** clean

## Your Task (One Measurable Task)

1. Install pandas/numpy/pytest (pip --user) since apply cycle requires pandas.
2. Apply the frozen snapshot (no provider calls): `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --apply-from universe/mcap_snapshot_20261129_112009.json --apply`
3. Run repo cycle: `PYTHONPATH=. python3 scripts/refresh_universe.py fixtures` then `grid` then `state` then `log` (new symbols only, full 66-pair grid).
4. Acceptance: `completed_cells == universe_n * 66` (new universe_n should be 284).

Never: rerun existing grid cells, re-fetch fixtures the grid already used, fetch candles unnecessarily, place orders, change EMA signal/fill/cost assumptions, use fixtures as market evidence, or blur confirmatory vs exploratory. Preserve negative/blocked results and `results/FINAL_DECISION.md`. Historical research only; free public data/no-cost tooling; follow AGENTS.md adaptive gate policy.

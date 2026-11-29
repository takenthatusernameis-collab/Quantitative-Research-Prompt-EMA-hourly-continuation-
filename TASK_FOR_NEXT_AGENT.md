# Task for Next Agent — EMA hourly continuation universe-refresh gate

**Time of handoff:** 2026-11-29T11:20:09Z. State `EXPANSION_AVAILABLE`, snapshot `mcap_snapshot_20261129_112009` (25/25 pages, 2500 entries, lowest rank 2500 / $1,316,104), floor `NUM/USDT` $1,381,779, `eligible_unseen_below_floor_count=2`, batch `HEART, TT`. Universe still 282; grid 18,612 (282×66). Env: python 3.12.3 + requests 2.31.0 only — pandas/numpy/pytest NOT importable; apply cycle requires pandas. Git tree clean.

## Your single measurable task

Install pandas (pip --user), then apply the frozen snapshot and run the repo cycle (fixtures -> grid -> state -> log) for the 2 new symbols only. Acceptance: `completed_cells == universe_n * 66` (expect 284×66). No provider calls during apply. Do not schedule wakeups.

Never: rerun existing grid cells, re-fetch fixtures the grid already used, fetch candles unnecessarily, place orders, change EMA signal/fill/cost assumptions, use fixtures as market evidence, or blur confirmatory vs exploratory. Preserve negative/blocked results and `results/FINAL_DECISION.md`. Historical research only; free public data/no-cost tooling; follow AGENTS.md adaptive gate policy.

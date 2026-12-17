# TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

Mirror of `INITIAL_TASK_FOR_NEXT_AGENT.md` (updated 2026-12-17T00:19Z). Offline gate check done: bound 2026-12-17T18:55:32.584114Z NOT ELAPSED (now 2026-12-17T00:19Z); no provider call, no --apply. Gate re-verified still not eligible (~18h36m remaining); state stays AWAITING_NEW_ELIGIBLE_CANDIDATES; eligible_unseen=0.

Snapshot `mcap_snapshot_20261216_185532` fetched 2026-12-16T18:55:32.584114Z: 2500 entries, 25/25 pages, lowest rank 2500 ($1,148,730). Floor moved to CWEB/USDT $1,171,778 (was NUM/USDT $1,198,385). coverage_reaches_below_floor=true. eligible_unseen_below_floor_count=0 → no new eligible candidates; state stays AWAITING_NEW_ELIGIBLE_CANDIDATES. Dry run only: universe/mcap_rank.json unchanged (366 symbols, applied snapshot mcap_snapshot_20261214_051432). next_eligible_refresh_at=2026-12-17T18:55:32.584114Z.

Grid fully complete (24,222 cells, all_symbols_processed=true, next_cell=null); PF re-verified earlier: 52/24,222 stored cells net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55) — full-sample only, none credible without OOS + 2x-cost check, do not promote. Fixtures: 371 CSVs; NS/USDT missing data/fixtures/NS_USDT.csv. Tests last verified 273 passed (2026-12-16T08:07Z); no code changed.

Next: wait for bound 2026-12-17T18:55:32Z; then run `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` exactly once (no --apply; allow ~17 min pacing); record snapshot id, coverage, floor, eligible_unseen, new bound; expand+resume grid only if eligible_unseen>0 AND coverage reaches below floor AND fixture/grid coverage exists; else state stays AWAITING. Full task text: INITIAL_TASK_FOR_NEXT_AGENT.md.

Resume the EMA hourly continuation universe-refresh gate.

**Read first:** `README.md`, `AGENTS.md`, `NEXT_AGENT_TASK.md` (latest gate-check row at end, `2026-12-15T16:17Z`).

**Current state (as of 2026-12-15T16:17:58Z):**
- Gate `next_eligible_refresh_at` = `2026-12-16T16:07:53.209266+00:00`. NOT ELIGIBLE until then (~23h50m remaining at 16:17Z verification). Verified via direct read of `universe/last_scan.json` and `scripts.refresh_gate.gate_status(state, now=2026-12-15T16:13:57Z)` (PYTHONPATH=.): eligible=false, bound=`2026-12-16T16:07:53.209266+00:00`, reason="the 24 h refresh bound 2026-12-16T16:07:53.209266+00:00 has not elapsed yet".
- State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, eligible_unseen=0, batch_selected=[] (per `universe/last_scan.json`, recorded 2026-12-15T16:07:53.708984Z).
- Latest scan `mcap_snapshot_20261215_160753`, snapshot_path `universe/mcap_snapshot_20261215_160753.json`, snapshot_source `CoinGecko public API /api/v3/coins/markets (vs_currency=usd, order=market_cap_desc)`, scanned_at `2026-12-15T16:07:53.209266+00:00`.
- Coverage: pages_requested=25, pages_fetched=25, all_requested_pages_returned=true, entries_count=2500, lowest_rank_covered=2500, lowest_market_cap_usd=1175066, coverage_reaches_below_floor=true (lowest $1,175,066 < floor $1,198,385), history_probe_failure_count=0.
- Floor: NUM/USDT $1,198,385. Eligible unseen below floor: 0.
- Universe_n=366 (`universe/mcap_rank.json` updated 2026-12-14T05:17:09Z, applied snapshot `mcap_snapshot_20261214_051432`). Last 5: TT/USDT, NUM/USDT, NS/USDT, CERE/USDT, CWEB/USDT.
- Baseline grid `results/20261022_134500_grid` complete: progress.json completed_cells=24222, next_cell=null, all_symbols_processed=true, stopped=false (n_symbols=368 in invocation list includes duplicates). No resume needed unless universe expands. Do NOT rerun grids.
- PF correction (verified 2026-12-15T16:17Z by direct scan of 24,222 `results/*/P*/summary.json`): 52 stored cells have net PF > 1 (max 2.227366213741068, BABYDOGE/USDT P50_55, 7 trades; 42 with ≥30 trades and stored Sharpe > 0) — full-sample only, none credible without OOS + 2×cost candidate_check; do not promote. Earlier NEXT_AGENT_TASK wording "all PF < 1 (max ~1.04)" was wrong and has been corrected there.
- Fixtures: 371 CSVs in `data/fixtures/`; `fetch_manifest.json` present (367 entries). NS/USDT is in the universe but has no `NS_USDT.csv` in `data/fixtures/` (verified this pass) — check fixture coverage before any future `--apply` involving new symbols.
- Tests: 273 passed in 94.40s, 0 failed (verified this pass 2026-12-15T16:17Z; fresh session had no deps, installed to user site: pytest 9.2.0 / numpy 2.5.5 / pandas 3.1.2 / requests 2.31.0).
- Prior eligible pass (already done, do not repeat): bound 2026-12-15T05:14:32Z elapsed, one 25-page pass ran 2026-12-15T16:07:53Z producing `mcap_snapshot_20261215_160753.json` with eligible_unseen=0; no apply (nothing new to apply). Do NOT fetch again until the 2026-12-16 bound.
- Offline gate check recorded this pass: detailed row `2026-12-15T16:17Z` appended to `NEXT_AGENT_TASK.md`; no provider calls, no apply, no grid work.

**What to do:**
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-16T16:07:53.209266+00:00`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md`, update this handoff + `TASK_FOR_NEXT_AGENT.md` if needed, and await/reschedule the scheduler wakeup. No provider calls.
3. If eligible: run at most one 25-page snapshot pass (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~17 min for the script's built-in pacing — do not let a short shell timeout kill it), recompute the floor offline, inspect the below-floor band, review any new candidate(s) for fixture/grid coverage before any `--apply`. Do NOT apply without coverage. Expand+resume grid only if eligible_unseen>0 AND coverage reaches below floor. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills, or blur confirmatory vs exploratory.

**Constraints:** historical research only; no orders/live/paper trading; preserve EMA signal/fill/cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow AGENTS.md gate policy.

**Wakeup:** scheduled `wku_27a7f1f0c001Q3Q82P39s3gMwZ` due `2026-12-16T16:12:53Z` (~5 min after the bound `2026-12-16T16:07:53.209266+00:00`). If rescheduling in a new session, keep that time (or ~5 min after the then-current bound).

Resume the EMA hourly continuation universe-refresh gate.

**Read first:** `README.md`, `AGENTS.md`, `NEXT_AGENT_TASK.md` (latest gate-check row at end, `2026-12-14T05:26Z`).

**Current state (as of 2026-12-14T05:26Z):**
- Gate `next_eligible_refresh_at` = `2026-12-15T05:14:32.207616+00:00`. NOT ELIGIBLE until then (~23h48m remaining at 05:26Z verification). Verified via direct read of `universe/last_scan.json` and `scripts.refresh_gate.gate_status(state, now=...)` (PYTHONPATH=.) at `2026-12-14T05:26:24Z`: eligible=false, bound=`2026-12-15T05:14:32.207616+00:00`, reason="the 24 h refresh bound 2026-12-15T05:14:32.207616+00:00 has not elapsed yet".
- State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261214_051432`, snapshot_path `universe/mcap_snapshot_20261214_051432.json`, snapshot_source `CoinGecko public API /api/v3/coins/markets (vs_currency=usd, order=market_cap_desc)`.
- Coverage: pages_requested=25, pages_fetched=25, all_requested_pages_returned=true, entries_count=2500, lowest_rank_covered=2500, lowest_market_cap_usd=1205093, coverage_reaches_below_floor=true (lowest $1,205,093 < floor $1,232,444).
- Expansion floor: TT/USDT $1,232,444. Eligible unseen below floor: 0 (CWEB/USDT was the only candidate and was applied). Below-floor band: none with tradable KuCoin USDT pair.
- Universe_n=366 (`universe/mcap_rank.json` updated 2026-12-14T05:17:09Z, applied snapshot `mcap_snapshot_20261214_051432`, added CWEB/USDT).
- Baseline grid `results/20261022_134500_grid` complete (24222 completed cells in progress.json, 366-symbol universe; n_symbols=366, all_symbols_processed=true, stopped=false, next_cell=null). No resume needed.
- Fixtures: 372 files in `data/fixtures/` incl. `fetch_manifest.json` = 371 CSVs on disk (verified this pass).
- Tests: 273 passed in 81.48s, 0 failed (verified 2026-12-14T05:26Z). Re-verified this session at 2026-12-14T05:49Z: gate NOT ELIGIBLE (eligible=false, bound=2026-12-15T05:14:32.207616+00:00, ~23h25m remaining), no provider calls, no apply; `PYTHONPATH=. python3 -m pytest tests/ -q` → 273 passed in 83.15s, 0 failed.
- Correction (carried): 52/24,222 stored cells have net PF > 1 (max 2.227366213741068, BABYDOGE/USDT P50_55, 7 trades; 42 with ≥30 trades and stored Sharpe > 0) — full-sample only, none credible without OOS + 2×cost candidate_check; do not promote; grid-dir aggregates stale (275/18,150).
- Data observation: SHR/USDT and NS/USDT are in the applied universe (mcap_rank.json) but have no entry in the fresh CoinGecko snapshot (unmatched, None mcap).
- Live pass (prior eligible branch, already done): bound `2026-12-14T01:04:29.313827+00:00` had elapsed; one 25-page pass ran (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`) producing snapshot `mcap_snapshot_20261214_051432.json`; eligible_unseen=1 (CWEB/USDT); applied via `--apply-from` (universe now 366 symbols). Grid resumed for new symbol and completed. Do NOT fetch again until the 2026-12-15 bound.
- Offline gate check recorded this pass: detailed row `2026-12-14T05:26Z` appended to `NEXT_AGENT_TASK.md`; no provider calls, no apply, grid work done. Tests re-run and passed.

**What to do:**
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-15T05:14:32.207616+00:00`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md`, update this handoff if needed, and await/reschedule the scheduler wakeup. No provider calls.
3. If eligible: run at most one 25-page snapshot pass (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~17 min for the script's built-in pacing — do not let a short shell timeout kill it), recompute the floor offline, inspect the below-floor band, review any new candidate(s) for fixture/grid coverage before any `--apply`. Do NOT apply without coverage. Expand+resume grid only if eligible_unseen>0 AND coverage reaches below floor. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills, or blur confirmatory vs exploratory.

**Constraints:** historical research only; no orders/live/paper trading; preserve EMA signal/fill/cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow AGENTS.md gate policy.

**Wakeup:** scheduled in this session as `wku_270dd74d2001ypN4aVhm7b4f7l` due `2026-12-14T01:05:33Z` (for the prior bound). For the new bound `2026-12-15T05:14:32.207616+00:00`, schedule a new wakeup at ~`2026-12-15T05:19:32Z` (~5 min after the bound). If rescheduling in a new session, keep that time (or ~5 min after the then-current bound).
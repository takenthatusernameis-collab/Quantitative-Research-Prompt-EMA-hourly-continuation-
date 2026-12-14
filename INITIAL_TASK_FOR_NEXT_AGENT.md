Resume the EMA hourly continuation universe-refresh gate.

**Read first:** `README.md`, `AGENTS.md`, `NEXT_AGENT_TASK.md` (latest gate-check row at end, `2026-12-14T21:40Z`).

**Current state (as of 2026-12-14T21:40Z):**
- Gate `next_eligible_refresh_at` = `2026-12-15T05:14:32.207616+00:00`. NOT ELIGIBLE until then (~7h34m remaining at 21:40Z verification). Verified via direct read of `universe/last_scan.json` and `scripts.refresh_gate.gate_status(state, now=...)` (PYTHONPATH=.) at `2026-12-14T21:40:27.718707+00:00`: eligible=false, bound=`2026-12-15T05:14:32.207616+00:00`, reason="the 24 h refresh bound 2026-12-15T05:14:32.207616+00:00 has not elapsed yet".
- Derived state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, eligible_unseen=0 after apply. Raw-record caveat: `universe/last_scan.json` still says state=`EXPANSION_AVAILABLE`, eligible_unseen_below_floor_count=1, batch_selected=[`CWEB/USDT`] (pre-apply record; `--apply-from` only rewrites `universe_n` on apply) — do not misread that as unseen work.
- Snapshot `mcap_snapshot_20261214_051432`, snapshot_path `universe/mcap_snapshot_20261214_051432.json`, snapshot_source `CoinGecko public API /api/v3/coins/markets (vs_currency=usd, order=market_cap_desc)`.
- Coverage: pages_requested=25, pages_fetched=25, all_requested_pages_returned=true, entries_count=2500, lowest_rank_covered=2500, lowest_market_cap_usd=1205093, coverage_reaches_below_floor=true (lowest $1,205,093 < record floor $1,232,444).
- Floors: record (pre-apply) floor TT/USDT $1,232,444. Recomputed offline vs current 366-symbol universe: floor (1212564, 'CWEB/USDT'), eligible_unseen=[] (0) against both floors. Below record floor: 19 entries ranks 2482–2500; only non-excluded is CWEB #2493 (now in universe); ACT/UP excluded `kucoin_pair_trades_a_different_asset`, other 16 `no_tradable_kucoin_spot_usdt_pair`.
- Universe_n=366 (`universe/mcap_rank.json` updated 2026-12-14T05:17:09Z, applied snapshot `mcap_snapshot_20261214_051432`, added CWEB/USDT).
- Baseline grid `results/20261022_134500_grid` complete (24222 completed cells in progress.json, 366-symbol universe; n_symbols=368 in invocation list includes duplicates, all_symbols_processed=true, stopped=false, next_cell=null). No resume needed.
- Fixtures: 372 files in `data/fixtures/` incl. `fetch_manifest.json` = 371 CSVs on disk (carried from prior pass; no fixture changes this pass).
- Tests: 273 passed in 80.49s, 0 failed (verified this pass 2026-12-14T21:40Z; system python3 has pytest 9.2.0 / numpy 2.5.5 / pandas 3.1.2 / requests 2.31.0 installed this pass). Re-verified gate NOT ELIGIBLE, no provider calls, no apply.
- Correction (carried): 52/24,222 stored cells have net PF > 1 (max 2.227366213741068, BABYDOGE/USDT P50_55, 7 trades; 42 with ≥30 trades and stored Sharpe > 0) — full-sample only, none credible without OOS + 2×cost candidate_check; do not promote; grid-dir aggregates stale (275/18,150).
- Data observation (carried): SHR/USDT, NUM/USDT and NS/USDT are in the applied universe (mcap_rank.json) but have no entry in the fresh CoinGecko snapshot (unmatched, None mcap; 3, not 2).
- Live pass (prior eligible branch, already done): bound `2026-12-14T01:04:29.313827+00:00` had elapsed; one 25-page pass ran at 2026-12-14T05:14:32Z (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`) producing snapshot `mcap_snapshot_20261214_051432.json`; eligible_unseen=1 (CWEB/USDT); applied via `--apply-from` (universe now 366 symbols). Grid resumed for new symbol and completed. Do NOT fetch again until the 2026-12-15 bound.
- Offline gate check recorded this pass: detailed row `2026-12-14T21:40Z` appended to `NEXT_AGENT_TASK.md`; no provider calls, no apply, grid work done. Tests re-run and passed.

**What to do:**
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-15T05:14:32.207616+00:00`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md`, update this handoff if needed, and await/reschedule the scheduler wakeup. No provider calls.
3. If eligible: run at most one 25-page snapshot pass (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~17 min for the script's built-in pacing — do not let a short shell timeout kill it), recompute the floor offline, inspect the below-floor band, review any new candidate(s) for fixture/grid coverage before any `--apply`. Do NOT apply without coverage. Expand+resume grid only if eligible_unseen>0 AND coverage reaches below floor. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills, or blur confirmatory vs exploratory.

**Constraints:** historical research only; no orders/live/paper trading; preserve EMA signal/fill/cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow AGENTS.md gate policy.

**Wakeup:** scheduled `wku_2733bdf16001AnGYfdt4YL97Yz` due `2026-12-15T05:19:32Z` (~5 min after the bound `2026-12-15T05:14:32.207616+00:00`). If rescheduling in a new session, keep that time (or ~5 min after the then-current bound).

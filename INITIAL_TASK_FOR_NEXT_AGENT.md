Resume the EMA hourly continuation universe-refresh gate.

**Read first:** `README.md`, `AGENTS.md`, `NEXT_AGENT_TASK.md` (latest gate-check row at end, `2026-12-13T01:40Z`).

**Current state (as of 2026-12-13T01:40:04Z):**
- Gate `next_eligible_refresh_at` = `2026-12-14T01:04:29.313827+00:00`. NOT ELIGIBLE until then (~23h24m remaining at 01:40:04Z verification). Verified via direct read of `universe/last_scan.json` and `scripts.refresh_gate.gate_status(state, now=...)` (PYTHONPATH=.) at `2026-12-13T01:40:04Z`: eligible=false, bound=`2026-12-14T01:04:29.313827+00:00`, reason="the 24 h refresh bound 2026-12-14T01:04:29.313827+00:00 has not elapsed yet".
- State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261213_010429`, snapshot_path `universe/mcap_snapshot_20261213_010429.json`, snapshot_source `CoinGecko public API /api/v3/coins/markets (vs_currency=usd, order=market_cap_desc)`.
- Coverage: pages_requested=25, pages_fetched=25, all_requested_pages_returned=true, entries_count=2500, lowest_rank_covered=2500, lowest_market_cap_usd=1206358, coverage_reaches_below_floor=true (lowest $1,206,358 < floor $1,209,566).
- Snapshot re-verified offline this pass: `scripts.fetch_mcap_snapshot.included_market_caps(snapshot, symbols, Path('data/fixtures'))`/`expansion_floor`/`select_expansion_candidates(snapshot, symbols, floor_mcap)` reproduce floor `(1209566, 'NUM/USDT')`, eligible_unseen=[] (0); below-floor band: #2499 MVLLB $1,208,967 and #2500 SN118 $1,206,358, both excluded (no_tradable_kucoin_spot_usdt_pair) → no batch, no `--apply` (dry run).
- Universe_n=365 (`universe/mcap_rank.json` unchanged, applied snapshot `mcap_snapshot_20261209_092908`, updated 2026-12-09T09:34:24Z).
- Baseline grid `results/20261022_134500_grid` complete (24222 completed cells in progress.json, 365-symbol universe; n_symbols=368 in invocation list includes duplicates, all_symbols_processed=true, stopped=false, next_cell=null). No resume needed.
- Fixtures: 372 files in `data/fixtures/` incl. `fetch_manifest.json` = 371 CSVs on disk (verified this pass).
- Tests: 273 passed in 136.03s (deps pytest/pandas/numpy installed in this environment during this session).
- Correction (carried, not re-scanned this pass): 52/24,222 stored cells have net PF > 1 (max 2.227366213741068, BABYDOGE/USDT P50_55, 7 trades; 42 with ≥30 trades and stored Sharpe > 0) — full-sample only, none credible without OOS + 2×cost candidate_check; do not promote; grid-dir aggregates stale (275/18,150).
- Data observation (carried): SHR/USDT and NS/USDT are in the applied universe (mcap_rank.json) but have no entry in the fresh CoinGecko snapshot (unmatched, None mcap) — same as the previous snapshot pass.
- Live pass executed this session (the prior task's eligible branch): the bound `2026-12-12T16:58:23.951388+00:00` had elapsed; one 25-page pass ran (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; the task's `timeout 900` could not bound the pass because the script's built-in pacing needs ~17 min). Snapshot `mcap_snapshot_20261213_010429.json`; state AWAITING_NEW_ELIGIBLE_CANDIDATES, eligible_unseen=0, batch_selected=[]; no `--apply` (universe/mcap_rank.json unchanged, 365 symbols).
- Offline gate check recorded: row `2026-12-13T01:40Z` appended to `NEXT_AGENT_TASK.md` (live 25-page pass executed; no retry).

- Offline gate check recorded this pass (2026-12-13T02:05Z): eligible=false, bound=2026-12-14T01:04:29.313827+00:00; no provider calls; no apply; no grid work. Wakeup scheduled for 2026-12-14T01:05:33Z.

**What to do:**
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-14T01:04:29.313827+00:00`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md`, update this handoff if needed, and await the scheduler wakeup. No provider calls.
3. If eligible: run at most one 25-page snapshot pass (`PYTHONPATH=. timeout 900 python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; note the pass can need ~17 min due to the script's built-in pacing, so do not let a shell timeout kill it), recompute the floor offline, inspect the below-floor band, update `universe/last_scan.json`, then review any new candidate(s) for fixture/grid coverage before any `--apply`. Do NOT apply without coverage. Expand+resume grid only if eligible_unseen>0 AND coverage reaches below floor. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills, or blur confirmatory vs exploratory.

**Constraints:** historical research only; no orders/live/paper trading; preserve EMA signal/fill/cost assumptions; no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow AGENTS.md gate policy.

**Wakeup:** none scheduled in this session; the next gate bound is `2026-12-14T01:04:29.313827+00:00` (24 h after the `2026-12-13T01:04:29.313827+00:00` pass). If rescheduling, keep that time.

# INITIAL_TASK_FOR_NEXT_AGENT.md — Resume the EMA hourly continuation universe-refresh gate

This file is the initial task message for the next agent. Read first: `README.md`, `AGENTS.md`, and the latest `## Gate-check row` at the end of `NEXT_AGENT_TASK.md`.

**Prior task COMPLETE.** The 2026-12-18T22:23Z bound elapsed and exactly one dry-run fetch ran (snapshot `mcap_snapshot_20261218_224737`, fetched 2026-12-18T22:47:37.804802Z, 25/25 pages, 2500 entries, lowest rank 2500 MARAX/USDT $1,202,588); 0 new eligible candidates; next 24 h bound `2026-12-19T22:47:37.804802Z`.

**This pass (2026-12-19T06:36Z) re-verified the gate; it is still NOT ELIGIBLE** (~16 h 11 m remaining); no provider call was made. `cancel_wakeup list` at session start returned NO pending wakeups (the `wku_28d03781f001IC54Esie4sD9G2` recorded by the 06:35Z pass was not pending), so a NEW wakeup `wku_28d0835110013pBg9r6eNCA5ZE` was scheduled due `2026-12-19T22:52:37Z` (~5 min after the bound), superseding stale `wku_28c0680c00013nqA6h3JjL7IEE`, `wku_28bf526a9001126JMo31KgnxvO`, `wku_28beded4f0019lbiNPiv977riZ`, `wku_28b9a1b2c3d4e5f6a7b8c9d0e1f2a3b4`, `wku_28b871edf001XCCegEIvqwuii6`, `wku_28b822c9f001SFQgtdcvgML3lD`, `wku_28b8054d3001Ge943hw814roE0`, `wku_28b65a19b001394gftGlhMYsT6`, `wku_28b577f51001Q3b8Hj7rVgyCyc` (none pending).

## Current state (verified 2026-12-19T06:35Z; gate re-verified this pass, no provider call)
- Gate: **NOT ELIGIBLE** at bound `2026-12-19T22:47:37.804802Z` (~16 h 12 m remaining). `gate_status` returns `eligible=False` with reason "the 24 h refresh bound 2026-12-19T22:47:37.804802+00:00 has not elapsed yet".
- Floor recomputed from the latest scan: **P2P/USDT $1,254,664** (was NUM/USDT $1,194,984). NUM/USDT, CWEB/USDT, TT/USDT, SHR/USDT and other included tickers resolve to None market cap in the fresh snapshot (ambiguous/missing CoinGecko entries), so the floor is the lowest non-None included cap. `coverage_reaches_below_floor=true`.
- `eligible_unseen_below_floor_count=0`; `batch_selected=[]`; state stays **AWAITING_NEW_ELIGIBLE_CANDIDATES**. `universe/mcap_rank.json` unchanged (366 symbols, updated_at 2026-12-14T05:17:09.192131Z, applied snapshot `mcap_snapshot_20261214_051432`, last5 TT/USDT, NUM/USDT, NS/USDT, CERE/USDT, CWEB/USDT).
- Latest scan `mcap_snapshot_20261218_224737`: 2131/2500 entries carry an exclusion_reason (1741 `no_tradable_kucoin_spot_usdt_pair`, 306 `insufficient_hourly_history_for_grid`, 55 `kucoin_pair_trades_a_different_asset`, 28 `stablecoin_or_fiat_pegged`, 1 `wrapped_or_staked_duplicate`); 0 non-excluded entries below the floor.
- Grid `results/20261022_134500_grid` **FULLY COMPLETE**: `completed_cells=24222`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (366 symbols × 66 pairs; the invocation list includes duplicates). Do NOT rerun; no resume needed unless the universe expands.
- PF: 52/24,222 stored cells have net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55, 7 trades; 45 with trade_count>=30 and sharpe_ratio>0) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Fixtures: 371 CSVs in `data/fixtures/`; `fetch_manifest.json` present (367 entries). NS/USDT is the only universe symbol with no `data/fixtures/NS_USDT.csv` — check fixture coverage before any future `--apply` involving new symbols.
- Tests: 273 passed, 0 failed (`PYTHONPATH=. /tmp/kvenv/bin/python -m pytest tests -q`, verified 2026-12-17T18:33Z). Default system python3 lacks pytest/numpy/pandas/requests — create a venv and install them to rerun. No code changes since, so no rerun was required.
- git at start of pass: clean (checkpoint commits only; latest ae5ba06de6); no code changes, only handoff/doc edits in this pass.
- Wakeup: `wku_28d0835110013pBg9r6eNCA5ZE` due `2026-12-19T22:52:37Z` (~5 min after the bound `2026-12-19T22:47:37Z`). On fire, re-verify the gate with a datetime before any provider call.

## What to do
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-19T22:47:37.804802+00:00`). Pass a **datetime** to `gate_status`, not a string (a string raises `TypeError`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md` (append a new `## Gate-check row — <UTC>Z (this pass)`), update `TASK_FOR_NEXT_AGENT.md` and this handoff, and ensure a wakeup due ~`2026-12-19T22:52:37Z` is pending — schedule it if expired or lost. No provider calls.
3. If eligible: run at most one 25-page snapshot dry-run (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~24 min for the script's built-in 30s/page pacing and 429 retries — do not let a short shell timeout kill it). Record snapshot id, coverage, floor, eligible_unseen, and new bound. Do NOT apply without coverage. Expand+resume the grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixture/grid coverage exists for new candidates. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

**Constraints:** historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the AGENTS.md adaptive research-gate policy (three distinct failed attempts across two independent data/source approaches or a documented structural limit → stop repeating and do the next bounded no-cost exploratory/source-independent task).

**Validation commands:**
```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
PYTHONPATH=. /tmp/kvenv/bin/python -m pytest tests -q   # or: python3 -m venv /tmp/kvenv && /tmp/kvenv/bin/pip install pytest numpy pandas requests
```

**Wakeup:** `wku_28d03781f001IC54Esie4sD9G2` due `2026-12-19T22:52:37Z` (~5 min after the bound `2026-12-19T22:47:37Z`). On fire, re-verify the gate with a datetime before any provider call.

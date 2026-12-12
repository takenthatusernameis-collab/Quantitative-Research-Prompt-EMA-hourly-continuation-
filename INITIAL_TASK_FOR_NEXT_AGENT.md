# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Handoff updated:** 2026-12-12T10:51:23Z. Last completed pass: offline gate check (row `2026-12-12T10:51Z` in `NEXT_AGENT_TASK.md`, superseding the 10:39Z row). Read `README.md`, `AGENTS.md`, `PROMPT.md` (§2.1.2, §2.1.5, §3.4), `NEXT_AGENT_TASK.md` (last rows), `universe/last_scan.json` and `universe/mcap_rank.json` first.

## 1. Status at handoff (verified 2026-12-12T10:51:23Z)

- **Gate: CLOSED.** Bound `2026-12-12T16:58:23.951388+00:00` NOT elapsed (~6h07m remaining at 2026-12-12T10:51Z). `gate_status` (scripts.refresh_gate, verified 2026-12-12T10:51:23.245196+00:00) = eligible=False. Offline-only until the bound elapses: **no provider calls, no `--apply`, and do not re-run the fetch.**
- **Why no fetch:** the fetch for the previous elapsed bound already ran exactly once at 2026-12-11T16:58:23Z and produced snapshot `mcap_snapshot_20261211_165823`; it was recorded offline at 2026-12-11T17:57Z via `fetch_mcap_snapshot.py --apply-from` (see 18:03Z row). The earlier 16:56Z row ("network unavailable, no snapshot") is **superseded** — do not retry on its basis.
- **Latest scan / universe:** state AWAITING_NEW_ELIGIBLE_CANDIDATES; eligible_unseen=0; coverage_reaches_below_floor=true; 365 symbols in `universe/mcap_rank.json` (unchanged; applied snapshot `mcap_snapshot_20261209_092908`, updated 2026-12-09T09:34:24Z); latest scan `mcap_snapshot_20261211_165823` (2500 entries, 25/25 pages, lowest covered rank 2500 at $1,168,040); expansion floor P2P/USDT $1,191,827 (fixture-resolved Sentinel P2P entry in the fresh snapshot — the rank-1500 "P2P Protocol" entry is a different asset; SHR/USDT and NS/USDT unmatched in the fresh snapshot; re-verified offline this pass via `included_market_caps`/`expansion_floor`/`select_expansion_candidates(snapshot, symbols, floor_mcap)`); fixtures 371 (verified this pass in `data/fixtures`).
- **Grid:** 24,222 completed cells in `results/20261022_134500_grid/progress.json`; all_symbols_processed=true; next_cell=None; stopped=false, stop_reason=null. Grid is complete for the current universe — no resume needed unless a future expansion adds symbols.
- **Tests:** `PYTHONPATH=. python3 -m pytest tests/ -q` → **273 passed in 81.66s, 0 failed** (verified this pass, 2026-12-12T10:50:38Z; install pytest/numpy/pandas `--user` first if missing in a fresh environment).
- **Correction (carried, not re-scanned this pass):** a read-only scan of all 24,222 on-disk cell `summary.json` files found **52 cells (0.21%) with stored net_profit_factor > 1**, max 2.227366213741068 (BABYDOGE/USDT P50_55, 7 trades; earlier rows transposed digits as 2.2273632137 — use the exact value); 42 of those have trade_count ≥ 30 and stored sharpe_ratio > 0. Stored summaries are full-sample (`oos_fraction=null`), so none meets the credible-candidate gate (net OOS PF > 1, net OOS Sharpe > 0, ≥30 OOS trades, PF > 1 under 2× costs — PROMPT.md §3.4 / `scripts/candidate_check.py`). **Do not promote any cell on stored-PF evidence.** 99.79% of cells have net PF ≤ 1; negative results preserved. On-disk aggregate `summary.json`/`per_pair.json`/`per_symbol.json` in the grid dir are stale (275 symbols / 18,150 cells) vs progress.json (24,222 cells) — do not cite them as current totals.
- **Uncommitted state (this pass):** working tree was clean at pass start; this pass modifies only `NEXT_AGENT_TASK.md` (new 10:51Z row), this file, and `TASK_FOR_NEXT_AGENT.md` — preserve them, do not revert. `universe/last_scan.json` (17:57Z recording on 2026-12-11) was unchanged this pass. The snapshot file `universe/mcap_snapshot_20261211_165823.json` itself is tracked.

## 2. Your task (one measurable item)

1. **If now < 2026-12-12T16:58:23.951388+00:00:** offline-only. Append one gate-check row to `NEXT_AGENT_TASK.md` (bound remaining, `gate_status`, grid progress, state, tests result). Grid is complete — no resume. Make no provider calls and no `--apply`. Update this file and `TASK_FOR_NEXT_AGENT.md` with the new timestamp/state.
2. **If now ≥ bound:** run exactly once `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`). Record snapshot id, coverage (pages/entries/lowest rank & mcap), floor, eligible_unseen count, and new bound in `NEXT_AGENT_TASK.md` + this file. If eligible_unseen > 0 AND coverage reaches below floor: expand per PROMPT.md §2.1 (append-only, market-cap descending), apply to `universe/mcap_rank.json`, then resume grid with the new n and `--max-cells 660`. Else: state stays AWAITING (grid already complete for current universe; no resume needed). Never fetch more than once per bound.
3. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect 273 passed, 0 failed; install pytest/numpy/pandas `--user` first if missing). Preserve all negative/blocked results; never select a winner on these full-sample summaries.

## 3. Validation commands

```bash
PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['all_symbols_processed'], p['next_cell'])"
cat universe/last_scan.json
PYTHONPATH=. python3 -m pytest tests/ -q
```

Historical research only; no live/paper trading, no paid services, no provider calls before the bound or more than once per bound (AGENTS.md / PROMPT.md §2.1.5). Never label a current-universe snapshot as point-in-time historical truth or confirmatory evidence.

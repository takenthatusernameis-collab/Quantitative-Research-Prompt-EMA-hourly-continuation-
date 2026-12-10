# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Handoff updated:** 2026-12-10T12:31Z. Prior offline gate check COMPLETED this pass (row `2026-12-10T12:31Z` in `NEXT_AGENT_TASK.md`). Read `README.md`, `AGENTS.md`, `PROMPT.md` (§2.1.2, §2.1.5, §3.4), `NEXT_AGENT_TASK.md` (last gate-check row, 2026-12-10T12:31Z), `universe/last_scan.json` and `universe/mcap_rank.json` first.
## 1. Status at handoff (verified 2026-12-10T12:09Z)

- **Gate:** bound `2026-12-11T09:52:06.846015+00:00` NOT elapsed (~21h42m remaining at 2026-12-10T12:09:36Z). `gate_status` (scripts.refresh_gate, verified 2026-12-10T12:09:36Z) = eligible=False. Offline-only until bound elapses. No provider calls, no `--apply`. The fetch that opened the previous bound already ran once on 2026-12-10T09:52:06Z (snapshot `mcap_snapshot_20261210_095206`); do not re-run it before the new bound.
- **Grid:** 24,222 completed cells in `results/20261022_134500_grid/progress.json`; all_symbols_processed=true; next_cell=None; stopped=false, stop_reason=null. No resume needed for current universe.
- **Universe/state:** 365 symbols; state AWAITING_NEW_ELIGIBLE_CANDIDATES; eligible_unseen=0; coverage_reaches_below_floor=true; floor P2P/USDT $1,211,094; applied snapshot `mcap_snapshot_20261209_092908`; latest scan `mcap_snapshot_20261210_095206` (2500 entries, 25/25 pages, lowest covered rank 2500, $1,196,701); fixtures 371.
- **Tests:** `PYTHONPATH=. python3 -m pytest tests/ -q` → **273 passed in 108.67s, 0 failed** (verified 2026-12-10T12:09Z; install pytest/numpy/pandas `--user` first if missing in a fresh environment).
- **Correction (read this):** prior rows claimed "all net PF < 1 (max ~1.04)". A read-only scan of all 24,222 on-disk cell `summary.json` files (re-verified 2026-12-10T10:51Z) found **52 cells (0.21%) with stored net_profit_factor > 1**, max 2.2274 (BABYDOGE/USDT P50_55, 7 trades); 42 of those have trade_count ≥ 30 and stored sharpe_ratio > 0. Stored summaries are full-sample (`oos_fraction=null`), so none meets the credible-candidate gate (net OOS PF > 1, net OOS Sharpe > 0, ≥30 OOS trades, PF > 1 under 2× costs — PROMPT.md §3.4 / `scripts/candidate_check.py`). **Do not promote any cell on stored-PF evidence.** 99.79% of cells have net PF ≤ 1; negative results preserved. On-disk aggregate `summary.json`/`per_pair.json`/`per_symbol.json` in the grid dir are stale (275 symbols / 18,150 cells) vs progress.json (24,222 cells) — do not cite them as current totals.

## 2. Your task (one measurable item)

1. **If now < 2026-12-11T09:52:06.846015+00:00:** offline-only. Append one gate-check row to `NEXT_AGENT_TASK.md` (grid progress, bound remaining, state, tests status). Grid is complete — no resume. Do not call any provider. Update this file and `TASK_FOR_NEXT_AGENT.md` with the new timestamp/state.
2. **If now ≥ bound:** run exactly once `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`). Record snapshot id, coverage (pages/entries/lowest rank & mcap), floor, eligible_unseen count, and new bound in `NEXT_AGENT_TASK.md` + this file. If eligible_unseen > 0 AND coverage reaches below floor: expand per PROMPT.md §2.1 (append-only, market-cap descending), apply to `universe/mcap_rank.json`, then resume grid with the new n and `--max-cells 660`. Else: state stays AWAITING (grid already complete for current universe; no resume needed).
3. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect 273 passed, 0 failed; install pytest/numpy/pandas `--user` first if missing). Preserve all negative/blocked results; never select a winner on these full-sample summaries.

## 3. Validation commands

```bash
PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['all_symbols_processed'], p['next_cell'])"
cat universe/last_scan.json
PYTHONPATH=. python3 -m pytest tests/ -q
```

Historical research only; no live/paper trading, no paid services, no provider calls before the bound (AGENTS.md / PROMPT.md §2.1.5).

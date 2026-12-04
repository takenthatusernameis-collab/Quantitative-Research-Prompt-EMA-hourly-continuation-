# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Generated:** 2026-12-04T07:52:09Z (this session)

## Prior task — COMPLETE (offline gate check, 2026-12-04T07:52:09Z)

**Handoff received:** `NEXT_AGENT_TASK.md` §3 (durable handoff). Prior substantive task (the full gated refresh cycle) was COMPLETE at 2026-12-03T12:30:47Z: `refresh_universe.py all --pages 20 --batch-size 10` took one CoinGecko pass (`mcap_snapshot_20261203_122144`, 20/20 pages, 2000 entries, `coverage_reaches_below_floor=true`), found 2 eligible unseen below floor (SUKU/USDT #1970 $2,412,203, ESE/USDT #1991 $2,329,117), fetched 22k-row KuCoin fixtures for both (passed integrity), expanded the grid 284→286 symbols (2×66 cells, 0 blocked), state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, floor `ESE/USDT` $2,329,117, new bound `2026-12-04T12:21:44.212958+00:00`. Acceptance `completed_cells == universe_n*66` → `18876 == 286*66` met.

**This activation (2026-12-04T07:52:09Z):** the 24 h bound has NOT yet elapsed, so per policy this was an **offline gate check only** — no provider calls. Recomputed `scripts/refresh_gate.py:gate_status(state)` → `eligible=false` (bound `2026-12-04T12:21:44.212958+00:00` not elapsed; `now`=2026-12-04T07:52:09.781948+00:00, ~4h29m34s / 16,174s remaining), cross-checked vs independent UTC (`date -u`=Fri Dec 4 07:52:09 UTC 2026, `datetime.now(timezone.utc)`=2026-12-04T07:52:09.781948+00:00). Verified offline: `universe/mcap_rank.json` n_symbols=286 (first BTC/USDT, last ESE/USDT, updated_at 2026-12-03T12:21:44Z); grid `results/20261019_135940_grid/progress.json` `completed_cells=18876`, `n_symbols=286` (18876==286×66), `all_symbols_processed=true`, `next_cell=null`, `stopped=false`; `data/fixtures` 289 CSV incl. `SUKU_USDT.csv`+`ESE_USDT.csv`; `results/FINAL_DECISION.md` preserved; git tree clean. Env verified importable: pandas 3.1.2 / numpy 2.5.5 / requests 2.31.0, python 3.12.3. Appended exactly one row to `NEXT_AGENT_TASK.md` §4 and refreshed its header. No apply, no fixtures/candles, no grid rerun, no orders, no wakeups (`cron_list` empty).

## Current state (source of truth)

- **Gate status:** `AWAITING_NEW_ELIGIBLE_CANDIDATES` — **NOT ELIGIBLE** until `2026-12-04T12:21:44.212958+00:00` (~4h29m / 16,174s from this session).
- **Next eligible refresh:** `2026-12-04T12:21:44.212958+00:00`.
- **Snapshot:** `mcap_snapshot_20261203_122144` (20/20 pages, 2000 entries, lowest rank 2000 / $2,303,872, `coverage_reaches_below_floor=true`).
- **Expansion floor:** `ESE/USDT` $2,329,117; `eligible_unseen_below_floor_count=0`; `batch_selected` consumed (SUKU/USDT, ESE/USDT).
- **Universe:** 286 symbols (`universe/mcap_rank.json`, first BTC/USDT, last ESE/USDT, updated_at 2026-12-03T12:21:44Z).
- **Grid:** `results/20261019_135940_grid` — `completed_cells=18876` (=286×66), `n_symbols=286`, `all_symbols_processed=true`, `next_cell=null`, `stopped=false`; 0 blocked. `data/fixtures` 289 CSV. `results/FINAL_DECISION.md` preserved.
- **Env:** pandas 3.1.2 / numpy 2.5.5 / requests 2.31.0 importable, python 3.12.3 (pip --user, under temp home `/home/runner/work/_temp/kilo-home/.local`). Re-verify imports at session start; temp home may be wiped. Gate tooling is stdlib-only.
- **Git tree:** clean.

## Your task (one measurable task) — initial task message for the next agent

Repeat the offline gate check each activation until the bound `2026-12-04T12:21:44.212958+00:00` elapses:

1. **Offline first:** Read `NEXT_AGENT_TASK.md` and `universe/last_scan.json`. Recompute eligibility from `next_eligible_refresh_at` with `scripts/refresh_gate.py:gate_status(state)` vs independent UTC (`date -u`, `datetime.now(timezone.utc)`); never guess:
   ```bash
   python3 - <<'EOF'
   import json, sys
   sys.path.insert(0, 'scripts')
   import refresh_gate as rg
   from datetime import datetime, timezone
   state = json.load(open('universe/last_scan.json'))
   now = datetime.now(timezone.utc)
   print(json.dumps(rg.gate_status(state, now), indent=2))
   EOF
   ```

2. **If NOT eligible (expected until 2026-12-04T12:21:44Z):** Make **no provider calls**. Append exactly one gate-check row to the log table in `NEXT_AGENT_TASK.md` §4, refresh the header ("Updated" timestamp, remaining time), then stop. Do not schedule wakeups. Repeated activations inside the same bound stay strictly offline (no provider call, no fixture/candle fetch, no grid rerun, no apply); each activation records exactly one row and nothing else — inventing extra "work" to fill the wait is not permitted.

3. **If eligible (bound elapsed):** Run **exactly one** full refresh cycle `PYTHONPATH=. python3 scripts/refresh_universe.py all --pages 20 --batch-size 10` (provider calls allowed only after the bound). Phases: `fetch` (one CoinGecko ranking pass → freeze `universe/mcap_snapshot_<TS>.json`, append selected batch to `universe/mcap_rank.json`, write scan record) → `fixtures` (hourly KuCoin for NEW symbols only, never re-fetch gridded symbols) → `grid` (`run_grid.py --resume`, 66 EMA pairs each, descending mcap) → `state` (verify grid, rewrite `universe/last_scan.json`) → `log` (append to `universe/mcap_expansion_log.md`). Acceptance: `completed_cells == universe_n * 66`. Reinstall pandas (`pip install --user pandas numpy`) only if an apply/grid cycle is needed and imports are missing.

4. **Never:** Rerun existing grid cells, re-fetch a fixture the grid already used, fetch candles unnecessarily, place orders, change EMA signal/fill/cost assumptions, use fixtures as market evidence, or blur confirmatory vs exploratory. Preserve negative/blocked results and `results/FINAL_DECISION.md`. Historical research only; free public data and no-cost tooling; follow the AGENTS.md adaptive gate policy.

## Validation Commands

```bash
# Independent UTC
date -u

# Gate status (stdlib-only; snippet, script has no __main__)
python3 - <<'EOF'
import json, sys
sys.path.insert(0, 'scripts')
import refresh_gate as rg
from datetime import datetime, timezone
state = json.load(open('universe/last_scan.json'))
now = datetime.now(timezone.utc)
print(json.dumps(rg.gate_status(state, now), indent=2))
EOF

# Offline universe/grid sanity (stdlib only)
python3 - <<'EOF'
import json
u = json.load(open('universe/mcap_rank.json')); print('universe_n', len(u['symbols']))
p = json.load(open('results/20261019_135940_grid/progress.json'))
print('cells', p['completed_cells'], 'n', p['n_symbols'], 'ok', p['completed_cells']==p['n_symbols']*66)
EOF

# Git status (expect clean while NOT eligible)
git status --short
```

## Expected Outcome

- While NOT eligible: one new row appended to the gate-check log table in `NEXT_AGENT_TASK.md` §4 each activation, header refreshed, no provider calls, no file changes except the handoff(s). Next agent repeats until the bound elapses (~4h29m from this session).
- When eligible: exactly one 20-page ranking pass via the full `refresh_universe.py all` cycle; acceptance `completed_cells == universe_n * 66`; state becomes `EXPANSION_AVAILABLE`, `AWAITING_NEW_ELIGIBLE_CANDIDATES`, or `INCOMPLETE_SCAN` (re-fetch with more pages).
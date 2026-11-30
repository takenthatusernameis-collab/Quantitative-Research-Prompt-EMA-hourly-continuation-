# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Generated:** 2026-11-30T10:10:27Z (this session)

## Prior task — COMPLETE (2026-11-30T10:10:27Z)

**Handoff received:** 2026-11-30T10:06:38Z. State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261129_112009` (25/25 pages, 2500 entries, lowest rank 2500 / $1,316,104, `coverage_reaches_below_floor=true`), floor `TT/USDT` $1,328,551, `eligible_unseen_below_floor_count=0`, batch `HEART/USDT` + `TT/USDT` both applied. Universe 284 symbols (BTC/USDT → TT/USDT), grid 18744/18744 complete (284×66). Fixtures: 286 CSV incl. `HEART_USDT.csv` (22,000 rows) + `TT_USDT.csv` (22,099 rows). Git tree clean. Env: python 3.12.3 + requests 2.31.0 only — pandas/numpy/pytest NOT importable (temp home wiped); gate tooling is stdlib-only.

**Done this session:**
1. Recomputed eligibility from `next_eligible_refresh_at` (`2026-11-30T11:20:09.008496+00:00`) via `scripts/refresh_gate.py:gate_status(state)` vs independent UTC (`date -u`=Mon Nov 30 10:10 UTC 2026, `datetime.now(timezone.utc)`=2026-11-30T10:10:27.500763+00:00) → `eligible=false`, bound not elapsed (~1h9m42s / ~4,182s remaining).
2. Verified offline: `universe/mcap_rank.json` n_symbols=284 (first BTC/USDT, last TT/USDT, updated_at 2026-11-29T11:27:13.320123Z); grid `results/20261019_135940_grid/progress.json` `completed_cells=18744`, `n_symbols=284`, `all_symbols_processed=true`, `next_cell=null`, `stopped=false` (18744==284×66); `data/fixtures` 286 CSV incl. HEART/USDT + TT/USDT; `results/FINAL_DECISION.md` present; git tree clean.
3. Appended exactly one gate-check row to the log table in `NEXT_AGENT_TASK.md` §4 (latest 2026-11-30T10:10:27Z; 376 lines total). Refreshed `NEXT_AGENT_TASK.md` header ("Updated" timestamp, remaining time, line count) and §5 "Exact next task" current-UTC line.
4. Made **no provider calls**. No `--apply`, no fixtures/candles, no grid rerun, no orders, no wakeups (`cron_list` empty). Git tree clean except the handoff edit.

## Current state (source of truth)

- **Gate status:** `AWAITING_NEW_ELIGIBLE_CANDIDATES` — NOT ELIGIBLE until `2026-11-30T11:20:09.008496+00:00`.
- **Next eligible refresh:** `2026-11-30T11:20:09.008496+00:00` (~1h9m42s from this session).
- **Snapshot:** `mcap_snapshot_20261129_112009` (25/25 pages, 2500 entries, `coverage_reaches_below_floor=true`).
- **Expansion floor:** `TT/USDT` $1,328,551; `eligible_unseen_below_floor_count=0`; `batch_selected=[HEART/USDT, TT/USDT]` (both applied).
- **Universe:** 284 symbols (`universe/mcap_rank.json`, n_symbols=284, first BTC/USDT, last TT/USDT).
- **Grid:** `results/20261019_135940_grid` — `completed_cells=18744`, `n_symbols=284`, `all_symbols_processed=true`, `next_cell=null`, `stopped=false`; 0 blocked.
- **Git tree:** clean except handoff/log edits.

## Your task (one measurable task)

Repeat the offline gate check each activation until the bound `2026-11-30T11:20:09.008496+00:00` elapses:

1. **Offline first:** Read `NEXT_AGENT_TASK.md` and `universe/last_scan.json`. Recompute eligibility from `next_eligible_refresh_at` with `scripts/refresh_gate.py:gate_status(state)` vs independent UTC (`date -u`, `datetime.now(timezone.utc)`); never guess. `refresh_gate.py` has no `__main__`, so invoke via a snippet:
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

2. **If NOT eligible (expected until 2026-11-30T11:20:09Z):** Make **no provider calls**. Append exactly one gate-check row to the log table in `NEXT_AGENT_TASK.md` §4, refresh the header ("Updated" timestamp, remaining time, line count) and the §5 current-UTC line, then stop. Do not schedule wakeups. Repeated activations inside the same bound stay strictly offline (no provider call, no fixture/candle fetch, no grid rerun, no apply); each activation records exactly one row and nothing else.

3. **If eligible (bound elapsed):** Run **exactly one** pass `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`; provider calls allowed only after the bound). Record snapshot id, coverage (must reach below the floor), floor, `eligible_unseen_below_floor_count`, new bound. Reinstall pandas (`pip install --user pandas numpy`) only if an apply cycle is needed.

4. **Never:** Rerun existing grid cells, re-fetch a fixture the grid already used, fetch candles unnecessarily, place orders, change EMA signal/fill/cost assumptions, use fixtures as market evidence, or blur confirmatory vs exploratory. Preserve negative/blocked results and `results/FINAL_DECISION.md`. Historical research only; free public data/no-cost tooling; follow the AGENTS.md adaptive gate policy.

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

# Git status (should be clean except handoff)
git status --short
```

## Expected Outcome

- One new row appended to the gate-check log table in `NEXT_AGENT_TASK.md` §4 each activation while NOT eligible.
- Header "Updated" timestamp / remaining time / line count and §5 current-UTC line refreshed.
- No provider calls, no file modifications except the handoff.
- Next agent repeats until bound elapses (~1h9m42s from this session), then takes exactly one ranking pass.
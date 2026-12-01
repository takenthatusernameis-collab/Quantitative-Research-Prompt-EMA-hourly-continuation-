# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Generated:** 2026-12-01T00:14:27Z (this session)

## Prior task — COMPLETE (2026-12-01T00:02:45Z)

**Handoff received:** `INITIAL_TASK_FOR_NEXT_AGENT.md` generated 2026-11-30T23:45:51Z. That handoff's task was the offline gate-check loop: re-check eligibility from `next_eligible_refresh_at` (then `2026-12-01T23:34:13.137648+00:00`) each activation, stay strictly offline inside the bound, and take exactly one 25-page ranking pass once the bound elapsed.

**What the prior session did:** Offline gate re-check only. Bound `2026-12-01T23:34:13.137648+00:00` not elapsed; state `AWAITING_NEW_ELIGIBLE_CANDIDATES`; no provider calls. Appended one gate-check row to `NEXT_AGENT_TASK.md` §4; refreshed header and §5 current-UTC line.

**Done this session (offline gate re-check only, 2026-12-01T00:02:45Z):**
1. Verified current UTC with `date -u` = Tue Dec 1 00:02:45 UTC 2026.
2. Recomputed eligibility with `scripts/refresh_gate.py:gate_status(state, now)`: `eligible=false`, bound `2026-12-01T23:34:13.137648+00:00` not elapsed; cross-checked against independent UTC. Remaining ~23h31m28s / ~84,688s.
3. Fixed line-382 corruption in `NEXT_AGENT_TASK.md` (duplicated fragment removed from the gate-check log table).
4. Appended exactly one gate-check row to `NEXT_AGENT_TASK.md` §4; refreshed the header ("Updated" timestamp, remaining time, line count → 383) and the §5 current-UTC line.
5. **No provider calls, no `--apply`, no universe change, no fixtures/candles fetched, no grid rerun, no orders, no wakeups (`cron_list` empty).** `results/FINAL_DECISION.md` untouched; EMA signal / fill / cost assumptions unchanged.

## Current state (source of truth)

- **Gate status:** `AWAITING_NEW_ELIGIBLE_CANDIDATES` — **NOT ELIGIBLE** until `2026-12-01T23:34:13.137648+00:00` (~23h31m / ~84,688s from this session).
- **Next eligible refresh:** `2026-12-01T23:34:13.137648+00:00`.
- **Snapshot:** `mcap_snapshot_20261130_233413` (25/25 pages, 2500 entries, lowest rank 2500 / $1,328,623, `coverage_reaches_below_floor=true`).
- **Expansion floor:** `SHR/USDT` $1,330,670; `eligible_unseen_below_floor_count=0`; `batch_selected=[]`.
- **Universe:** 284 symbols (`universe/mcap_rank.json`, first BTC/USDT, last TT/USDT, unchanged).
- **Grid:** `results/20261019_135940_grid` — `completed_cells=18744` (=284×66), `n_symbols=284`, `all_symbols_processed=true`, `next_cell=null`, `stopped=false`; 0 blocked. `data/fixtures` 286 CSV. `results/FINAL_DECISION.md` preserved.
- **Env:** python 3.12.3 + requests 2.31.0 only — pandas/numpy/pytest NOT importable (temp home wiped). Gate tooling is stdlib-only.
- **Git tree:** clean except handoff edits this session.

## Your task (one measurable task) — initial task message for the next agent

Repeat the offline gate check each activation until the bound `2026-12-01T23:34:13.137648+00:00` elapses:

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

2. **If NOT eligible (expected until 2026-12-01T23:34:13Z):** Make **no provider calls**. Append exactly one gate-check row to the log table in `NEXT_AGENT_TASK.md` §4, refresh the header ("Updated" timestamp, remaining time, line count) and the §5 "Exact next task" current-UTC line, then stop. Do not schedule wakeups. Repeated activations inside the same bound stay strictly offline (no provider call, no fixture/candle fetch, no grid rerun, no apply); each activation records exactly one row and nothing else.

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
- Next agent repeats until bound elapses (~23h31m from this session), then takes exactly one 25-page ranking pass.

# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Generated:** 2026-11-30T23:43:41Z (this session)

## Prior task — COMPLETE (2026-11-30T23:43:41Z)

**Handoff received:** `INITIAL_TASK_FOR_NEXT_AGENT.md` generated 2026-11-30T10:10:27Z. That handoff's task was the offline gate-check loop: re-check eligibility from `next_eligible_refresh_at` (then `2026-11-30T11:20:09.008496+00:00`) each activation, stay strictly offline inside the bound, and take exactly one 25-page ranking pass once the bound elapsed.

**What the prior session actually did (committed 2026-11-30T23:31:12Z, commit `8b075a3048`):** the bound elapsed, and it ran a ranking pass at `2026-11-30T23:15:47Z` — but with `--pages 1` (100 entries, `coverage_reaches_below_floor=false`). That produced `state=INCOMPLETE_SCAN`, wrongly recorded the expansion floor as `BDX/USDT $459,908,662`, and set a fresh 24 h bound `2026-12-01T23:15:47.575459+00:00`. The handoff files were **not** updated to reflect this, so the durable handoff was stale.

**Done this session (corrective completion):**
1. Read `README.md`, `AGENTS.md`, `PROMPT.md`, `NEXT_AGENT_TASK.md`, `TASK_FOR_NEXT_AGENT.md`, `universe/last_scan.json`, `universe/mcap_rank.json`, and `scripts/refresh_gate.py` / `scripts/fetch_mcap_snapshot.py`.
2. Confirmed the recorded state was a defective `INCOMPLETE_SCAN` (1 page). Per `scripts/refresh_gate.py` (`require_open_gate` docstring: the override is "the documented way to run one extra pass (for example after a pass that came back incomplete)") and `TASK_FOR_NEXT_AGENT.md` ("If `INCOMPLETE_SCAN`: fetch more pages … and re-run fetch phase"), took **exactly one** corrective 25-page pass with a written override:
   `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10 --override-gate --override-reason "Corrective re-fetch after the 2026-11-30T23:15:47Z pass returned INCOMPLETE_SCAN (pages_requested=1, 100 entries, coverage_reaches_below_floor=false); documented remedy per scripts/refresh_gate.py and TASK_FOR_NEXT_AGENT.md. No --apply."`
   → froze `universe/mcap_snapshot_20261130_233413.json` (25/25 pages, 2500 entries, lowest rank 2500 / $1,328,623). The wrapper process was killed before it flushed `last_scan.json`, so the record was rebuilt from the frozen snapshot with **no further provider call**:
   `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --apply-from universe/mcap_snapshot_20261130_233413.json` (no `--apply`).
3. Result: `state=AWAITING_NEW_ELIGIBLE_CANDIDATES`, `coverage_reaches_below_floor=true`, floor `SHR/USDT $1,330,670`, `eligible_unseen_below_floor_count=0`, `batch_selected=[]`, new bound `2026-12-01T23:34:13.137648+00:00`.
4. **No `--apply`, no universe change, no fixtures/candles fetched, no grid rerun, no orders, no wakeups (`cron_list` empty).** `results/FINAL_DECISION.md` untouched; EMA signal / fill / cost assumptions unchanged.

## Current state (source of truth)

- **Gate status:** `AWAITING_NEW_ELIGIBLE_CANDIDATES` — **NOT ELIGIBLE** until `2026-12-01T23:34:13.137648+00:00` (~23h50m / ~85,831s from this session).
- **Next eligible refresh:** `2026-12-01T23:34:13.137648+00:00`.
- **Snapshot:** `mcap_snapshot_20261130_233413` (25/25 pages, 2500 entries, lowest rank 2500 / $1,328,623, `coverage_reaches_below_floor=true`).
- **Expansion floor:** `SHR/USDT` $1,330,670; `eligible_unseen_below_floor_count=0`; `batch_selected=[]`.
- **Universe:** 284 symbols (`universe/mcap_rank.json`, first BTC/USDT, last TT/USDT, unchanged).
- **Grid:** `results/20261019_135940_grid` — `completed_cells=18744` (=284×66), `n_symbols=284`, `all_symbols_processed=true`, `next_cell=null`, `stopped=false`; 0 blocked. `data/fixtures` 286 CSV. `results/FINAL_DECISION.md` preserved.
- **Env:** python 3.12.3 + requests 2.31.0 only — pandas/numpy/pytest NOT importable (temp home wiped). Gate tooling is stdlib-only.
- **Git tree:** only `universe/last_scan.json` modified + new `universe/mcap_snapshot_20261130_233413.json` (untracked); handoff/log edits this session.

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
- Next agent repeats until bound elapses (~23h50m from this session), then takes exactly one 25-page ranking pass.
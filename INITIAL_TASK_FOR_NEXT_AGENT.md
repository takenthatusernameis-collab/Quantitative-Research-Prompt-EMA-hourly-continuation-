# Initial task for next agent — EMA hourly continuation universe-refresh gate (updated 2027-01-02T17:31Z)

> **AUTHORITATIVE CURRENT STATE — 2027-01-02T17:31Z (offline wait; gate NOT ELIGIBLE until bound 2027-01-03T11:30:41.457051Z).** Gate re-verified with a datetime at `2027-01-02T17:31:20Z`: `eligible=False`, `bound=2027-01-03T11:30:41.457051+00:00`, reason="the 24 h refresh bound ... has not elapsed yet". State `AWAITING_NEW_ELIGIBLE_CANDIDATES`; `eligible_unseen_below_floor_count=0`; `batch_selected=[]`; floor **ZKJ/USDT $1,139,717**; snapshot `mcap_snapshot_20270102_113041`; `next_eligible_refresh_at=2027-01-03T11:30:41.457051+00:00`. Universe `universe/mcap_rank.json` 368 entries / 365 unique, snapshot_id `mcap_snapshot_20261228_025755` (unchanged; dry run only, no `--apply`). Grid `results/20261022_134500_grid`: 24,354 completed cells across 369 symbols; NS/USDT has no fixture and is the only symbol not run — do NOT rerun. Maintenance complete (child grid 17,556 cells; `C_min_risk_atr` and `C_stricter_trend` complete). Tests 273 passed, 0 failed (last full suite 2026-12-30T15:09Z); no code changes since 2026-12-21T01:18Z. Wakeup `wku_2d7775252001BfKWH1bKk6NeVY` due `2027-01-03T11:35:41Z` (~5 min after bound). No post-bound dry-run exists for the current bound (`last_scan.scanned_at` equals the pre-bound dry-run at 2027-01-02T11:30:41.457051Z). The 17:20Z and 17:25Z passes were COMPLETE but their wakeups were not visible/pending in this fresh session (and the 17:29Z pass's wakeup likewise); this pass re-armed a new wakeup and rewrote this initial task message.

## Prior pass status

- **2027-01-02T11:31Z — COMPLETE.** Gate re-verified eligible at 11:24:13Z; ran exactly one 25-page dry-run (`python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`, no `--override-gate`). Result: `eligible_unseen=0`, `coverage_reaches_below_floor=true`, no expansion; new bound `2027-01-03T11:30:41.457051Z`.
- **2027-01-02T11:32Z / 11:37Z / 11:46Z / 11:51Z — offline waits.** Re-verified NOT ELIGIBLE; no provider call, no `--apply`, no expansion, no grid rerun, no candle fetch, no code/data changes. 11:51Z armed `wku_2d63d8efd001PZBJ8X0Ph7cULM` due 2027-01-03T11:35:41Z.
- **2027-01-02T17:20Z — COMPLETE (prior pass).** Re-verified NOT ELIGIBLE at 17:20:48Z (~18h10m remaining); re-armed `wku_2d76b3dee001u1ELMliL3WIPli` due 2027-01-03T11:35:41Z. Handoff/docs only; no code/data changes; no commit requested. That wakeup was not visible/pending in the 2027-01-02T17:25Z fresh session.
- **2027-01-02T17:25Z — COMPLETE (this pass).** Re-verified NOT ELIGIBLE at 17:25:43Z (~18h05m remaining); no pending wakeup was visible, so re-armed `wku_2d76fa612001K5c8GatevGYoQv` due 2027-01-03T11:35:41Z. Rewrote this initial task message; added full gate-check rows to `TASK_FOR_NEXT_AGENT.md` and `NEXT_AGENT_TASK.md`. Handoff/docs only; no code/data changes; no commit requested.

- **2027-01-02T17:29Z — COMPLETE (this pass).** Re-verified NOT ELIGIBLE at 17:29:49Z (~18h01m remaining); no pending wakeup visible in this session, so re-armed `wku_2d7739b9e001qssd23pGDcSfRW` due 2027-01-03T11:35:41Z. Handoff/docs only; no code/data changes; no commit requested.

- **2027-01-02T17:31Z — COMPLETE (this pass).** Re-verified NOT ELIGIBLE at 17:31:20Z (~17h59m remaining); no pending wakeup was visible in this fresh session (`cron_list`/`cancel_wakeup` empty), so re-armed `wku_2d7775252001BfKWH1bKk6NeVY` due 2027-01-03T11:35:41Z. Rewrote this initial task message; added full gate-check rows to `TASK_FOR_NEXT_AGENT.md` and `NEXT_AGENT_TASK.md`. Handoff/docs only; no code/data changes; no commit requested.

1. **Do not touch the provider before `2027-01-03T11:30:41.457051Z`.** If you are reading this before that bound, do nothing and wait; the wakeup is armed for ~5 minutes after the bound. If you are reading after it, continue at step 2.
2. Re-check `gate_status(universe/last_scan.json)` with a **datetime**. If eligible, first check whether `universe/last_scan.json` already contains a post-bound dry-run for the current bound (`scanned_at`/`recorded_at` >= the new bound). If one exists, do **not** re-run; record it and re-arm ~24 h after the new bound. If none exists, run exactly one 25-page dry-run (no `--apply`, no `--override-gate`):
   `python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`
   Record snapshot id/coverage/floor/`eligible_unseen`/new bound. Only expand+resume the grid if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested. Otherwise record the offline wait and re-arm ~24 h after the new bound.
3. **Never:** rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading. Never use `--override-gate` without an explicit written reason.

## Validation command

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
```

## Bottom line

The gate is NOT ELIGIBLE until the bound `2027-01-03T11:30:41.457051Z`. This pass (2027-01-02T17:31Z) re-verified that at `17:31:20Z` (~17h59m remaining), made no provider call, no `--apply`, no expansion, no grid rerun, no candle fetch, and no code/data changes, and armed the post-bound wakeup `wku_2d7775252001BfKWH1bKk6NeVY` due `2027-01-03T11:35:41Z`. On wakeup, perform the single gated post-bound dry-run (if eligible and no post-bound dry-run exists) or record the offline wait and re-arm ~24 h after the new bound. Handoff/docs only; no commit requested.
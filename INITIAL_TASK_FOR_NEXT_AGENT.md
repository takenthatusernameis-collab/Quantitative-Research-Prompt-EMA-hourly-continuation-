# INITIAL TASK FOR NEXT AGENT

Gate is NOT ELIGIBLE until bound 2026-12-28T01:45:33.181953Z (~18h from 2026-12-27T07:38Z).

State: EXPANSION_AVAILABLE. Eligible unseen candidate: STREAM/USDT (rank 2388, mcap $1,367,061) below floor BOSON/USDT $1,467,430. No fixture data/fixtures/STREAM_USDT.csv exists, so no expansion/apply permitted until a fixture is fetched in a separate bounded task.

Grid is fully complete (24,288 cells, next_cell=null). Tests last verified 273 passed, 0 failed.

YOUR TASK (offline wait unless bound elapsed):
1. Re-verify gate: PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json')), now=datetime.datetime.now(datetime.timezone.utc)))".
2. If eligible=False: record a gate-check row in NEXT_AGENT_TASK.md (no provider call, no --apply, no grid rerun), and arm a wakeup ~5 min after the new bound. Stop.
3. If eligible=True: run exactly one dry-run fetch `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply). Record snapshot id, coverage, floor, eligible_unseen, new bound. Only apply + resume grid if eligible_unseen>0 AND coverage_reaches_below_floor AND fixtures exist for new candidates; STREAM/USDT currently has no fixture, so do not apply without fetching it first in a separate bounded task.

Do not query the provider before the bound elapses. Do not commit unless asked.
EOF
filePath">
/home/runner/work/Quantitative-Research-Prompt-EMA-hourly-continuation-/Quantitative-Research-Prompt-EMA-hourly-continuation-/INITIAL_TASK_FOR_NEXT_AGENT.md
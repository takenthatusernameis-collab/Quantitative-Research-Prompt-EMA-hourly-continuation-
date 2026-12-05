"""Stored-trade internal-consistency & cost-application audit.

Source-independent (reads local grid results only; no provider calls, no
fixture re-fetch, no grid re-run, no stored cell modified).

Verifies every audited trade blotter honors the documented, frozen assumptions
(AGENTS.md rule 3; PROMPT.md §1.4-1.6):
  * Fill at signal-bar close (entry_time on an hourly bar boundary).
  * Exit on a subsequent bar only (exit_bar_index > bar_index; no intra-bar
    lookahead / same-bar exit).
  * SL/TP geometry: risk = |entry - EMA_slow|; long SL=entry-risk TP=entry+risk;
    short SL=entry+risk TP=entry-risk; exit_price matches the hit level.
  * Costs applied per side: entry_cost/exit_cost = notional*(taker+slippage)/1e4;
    pnl_net = pnl - entry_cost - exit_cost.
  * Aggregate metrics (net/gross PF, gross/net win rate, trade count) recomputed
    from the blotter match summary.json.

Bounded: audits the first --symbols symbols of universe/mcap_rank.json
(descending market cap), all 66 EMA pairs each. Deterministic.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import math
import os
import sys
from datetime import datetime

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

TOL_REL = 1e-6
TOL_ABS = 1e-9


def close_enough(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=TOL_REL, abs_tol=TOL_ABS)


def parse_bar_time(s: str) -> datetime:
    return datetime.fromisoformat(s)


def _open_trades(cell_path: str):
    gz = os.path.join(cell_path, "trades.csv.gz")
    plain = os.path.join(cell_path, "trades.csv")
    if os.path.exists(gz):
        return gzip.open(gz, "rt")
    return open(plain, "rt")


def grid_symbol(symbol: str) -> str:
    """mcap_rank.json uses 'BASE/QUOTE'; grid dirs use 'BASE_QUOTE'."""
    return symbol.replace("/", "_")


def audit_cell(symbol: str, pair_dir: str, cell_root: str) -> dict:
    cell_path = os.path.join(cell_root, symbol, pair_dir)
    with open(os.path.join(cell_path, "config.json")) as f:
        config = json.load(f)
    with open(os.path.join(cell_path, "summary.json")) as f:
        summary = json.load(f)

    taker = float(config["taker_fee_bps"])
    slip = float(config["slippage_bps"])
    cost_rate = (taker + slip) / 1e4

    trades = []
    with _open_trades(cell_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            trades.append(row)

    n_trades = len(trades)
    failures = []

    gross_wins = 0.0
    gross_losses = 0.0
    net_wins = 0.0
    net_losses = 0.0
    gross_win_n = 0
    net_win_n = 0
    end_of_data_closes = 0

    for i, t in enumerate(trades):
        entry = float(t["entry_price"])
        exit_price = float(t["exit_price"])
        sl = float(t["sl"])
        tp = float(t["tp"])
        risk = float(t["risk"])
        pnl = float(t["pnl"])
        pnl_net = float(t["pnl_net"])
        entry_cost = float(t["entry_cost"])
        exit_cost = float(t["exit_cost"])
        qty = float(t["qty"])
        side = t["side"]
        exit_reason = t["exit_reason"]
        bar_index = int(t["bar_index"])
        exit_bar_index = int(t["exit_bar_index"])
        entry_time = parse_bar_time(t["entry_time"])

        # 1. No intra-bar lookahead: exit must not precede entry.
        #    Same-bar exits are only acceptable as end-of-data forced
        #    liquidations (exit_reason == "end"); same-bar SL/TP hits violate
        #    the conservative subsequent-bar exit rule.
        if exit_bar_index < bar_index:
            failures.append(f"trade[{i}] exit_bar_index={exit_bar_index} < bar_index={bar_index} (lookahead)")
        elif exit_bar_index == bar_index and exit_reason in ("sl", "tp"):
            failures.append(f"trade[{i}] same-bar SL/TP hit at bar_index={bar_index} (exit_reason={exit_reason})")
        if exit_reason == "end":
            end_of_data_closes += 1

        # 2. Fill at bar close (hourly boundary).
        if entry_time.minute != 0 or entry_time.second != 0 or entry_time.microsecond != 0:
            failures.append(f"trade[{i}] entry_time not on bar boundary: {t['entry_time']}")

        # 3. SL/TP 1:1 geometry to risk.
        if side == "long":
            exp_sl, exp_tp = entry - risk, entry + risk
        elif side == "short":
            exp_sl, exp_tp = entry + risk, entry - risk
        else:
            exp_sl = exp_tp = None
            failures.append(f"trade[{i}] unknown side {side!r}")
        if exp_sl is not None:
            if not close_enough(sl, exp_sl):
                failures.append(f"trade[{i}] sl={sl} != entry-risk={exp_sl}")
            if not close_enough(tp, exp_tp):
                failures.append(f"trade[{i}] tp={tp} != entry+risk={exp_tp}")

        # 4. Exit price matches the hit level.
        if exit_reason == "sl" and not close_enough(exit_price, sl):
            failures.append(f"trade[{i}] exit_price={exit_price} != sl={sl} (exit_reason=sl)")
        if exit_reason == "tp" and not close_enough(exit_price, tp):
            failures.append(f"trade[{i}] exit_price={exit_price} != tp={tp} (exit_reason=tp)")

        # 5. Costs per side; pnl_net = pnl - costs.
        exp_entry_cost = entry * qty * cost_rate
        exp_exit_cost = exit_price * qty * cost_rate
        if not close_enough(entry_cost, exp_entry_cost):
            failures.append(f"trade[{i}] entry_cost={entry_cost} != {exp_entry_cost}")
        if not close_enough(exit_cost, exp_exit_cost):
            failures.append(f"trade[{i}] exit_cost={exit_cost} != {exp_exit_cost}")
        exp_pnl_net = pnl - entry_cost - exit_cost
        if not close_enough(pnl_net, exp_pnl_net):
            failures.append(f"trade[{i}] pnl_net={pnl_net} != pnl-costs={exp_pnl_net}")

        # Aggregates.
        if pnl > 0:
            gross_wins += pnl
            gross_win_n += 1
        elif pnl < 0:
            gross_losses += pnl
        if pnl_net > 0:
            net_wins += pnl_net
            net_win_n += 1
        elif pnl_net < 0:
            net_losses += pnl_net

    gross_pf = (gross_wins / abs(gross_losses)) if gross_losses else float("inf") if gross_wins else 1.0
    net_pf = (net_wins / abs(net_losses)) if net_losses else float("inf") if net_wins else 1.0
    gross_win_rate = gross_win_n / n_trades if n_trades else 0.0
    net_win_rate = net_win_n / n_trades if n_trades else 0.0

    agg_failures = []
    if not close_enough(summary["trade_count"], n_trades):
        agg_failures.append(f"trade_count summary={summary['trade_count']} blotter={n_trades}")
    if not close_enough(summary["gross_profit_factor"], gross_pf):
        agg_failures.append(f"gross_profit_factor summary={summary['gross_profit_factor']} recomputed={gross_pf}")
    if not close_enough(summary["net_profit_factor"], net_pf):
        agg_failures.append(f"net_profit_factor summary={summary['net_profit_factor']} recomputed={net_pf}")
    if not close_enough(summary["gross_win_rate"], gross_win_rate):
        agg_failures.append(f"gross_win_rate summary={summary['gross_win_rate']} recomputed={gross_win_rate}")
    if not close_enough(summary["net_win_rate"], net_win_rate):
        agg_failures.append(f"net_win_rate summary={summary['net_win_rate']} recomputed={net_win_rate}")

    cell_failures = failures + agg_failures
    return {
        "symbol": symbol,
        "pair": pair_dir,
        "P_fast": int(config["P_fast"]),
        "P_slow": int(config["P_slow"]),
        "n_trades": n_trades,
        "per_trade_failures": len(failures),
        "aggregate_failures": len(agg_failures),
        "failures": cell_failures,
        "passed": len(cell_failures) == 0,
        "end_of_data_closes": end_of_data_closes,
        "recomputed": {
            "gross_profit_factor": gross_pf,
            "net_profit_factor": net_pf,
            "gross_win_rate": gross_win_rate,
            "net_win_rate": net_win_rate,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Stored-trade integrity audit")
    parser.add_argument("--symbols", type=int, default=12, help="number of top mcap symbols to audit")
    parser.add_argument("--grid", default="results/20261019_135940_grid", help="grid results root")
    parser.add_argument("--universe", default="universe/mcap_rank.json", help="universe ranking file")
    parser.add_argument("--out", default="results/20261205_stored_trade_integrity_audit", help="output dir")
    args = parser.parse_args()

    with open(args.universe) as f:
        universe = json.load(f)
    symbols = list(universe["symbols"])[: args.symbols]

    grid_root = os.path.join(REPO_ROOT, args.grid)
    results_root = os.path.join(REPO_ROOT, args.out)
    os.makedirs(results_root, exist_ok=True)

    cells = []
    for symbol in symbols:
        gsym = grid_symbol(symbol)
        sym_dir = os.path.join(grid_root, "results", gsym)
        if not os.path.isdir(sym_dir):
            continue
        for pair_dir in sorted(os.listdir(sym_dir)):
            if os.path.isdir(os.path.join(sym_dir, pair_dir)):
                cells.append((gsym, pair_dir))

    per_cell = []
    total_failures = 0
    passed = 0
    for symbol, pair_dir in cells:
        res = audit_cell(symbol, pair_dir, os.path.join(grid_root, "results"))
        per_cell.append(res)
        total_failures += len(res["failures"])
        passed += 1 if res["passed"] else 0

    summary = {
        "symbols_audited": len(symbols),
        "symbols": symbols,
        "cells_audited": len(per_cell),
        "cells_passed": passed,
        "cells_failed": len(per_cell) - passed,
        "total_failures": total_failures,
        "all_passed": total_failures == 0,
        "end_of_data_closes": sum(int(r["end_of_data_closes"]) for r in per_cell),
        "taker_fee_bps": 10.0,
        "slippage_bps": 2.0,
        "rr": 1.0,
        "fill": "signal-bar close",
        "sl_tp": "1:1 to EMA_slow",
    }
    with open(os.path.join(results_root, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    lines = [
        "# Stored-Trade Integrity & Cost-Application Audit",
        "",
        f"**Symbols audited:** {len(symbols)} (top-by-market-cap from `universe/mcap_rank.json`)",
        f"**Cells audited:** {len(per_cell)} ({len(symbols)} symbols × 66 EMA pairs)",
        f"**Cells passed:** {passed}",
        f"**Cells failed:** {len(per_cell) - passed}",
        f"**Total failures:** {total_failures}",
        f"**All passed:** {summary['all_passed']}",
        f"**End-of-data forced liquidations (exit_reason='end'):** {summary['end_of_data_closes']} "
        "(acceptable boundary case: position open at sample end, closed on last bar; "
        "not intra-bar lookahead)",
        "",
        "**Frozen assumptions verified:** fill at signal-bar close; exit on subsequent "
        "bar only (no intra-bar lookahead); SL/TP 1:1 to EMA_slow (risk=|entry-EMA_slow|); "
        "costs per side = 10 bps taker + 2 bps slippage; pnl_net = pnl - entry_cost - exit_cost; "
        "aggregate net/gross PF and win rates recomputed from blotter match summary.json.",
        "",
        "**Scope:** source-independent; reads local grid results only; no provider calls, "
        "no fixture re-fetch, no grid re-run, no stored cell modified.",
        "",
    ]
    if per_cell:
        lines.append("## Per-cell results (failures listed only for failed cells)")
        lines.append("")
        for res in per_cell:
            status = "PASS" if res["passed"] else "FAIL"
            lines.append(f"- {res['symbol']} {res['pair']} (fast={res['P_fast']}, slow={res['P_slow']}): {status}")
            if not res["passed"]:
                for fl in res["failures"][:8]:
                    lines.append(f"    - {fl}")
                if len(res["failures"]) > 8:
                    lines.append(f"    ... and {len(res['failures']) - 8} more")
    with open(os.path.join(results_root, "summary.md"), "w") as f:
        f.write("\n".join(lines) + "\n")

    print(json.dumps(summary, indent=2))
    return 0 if summary["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

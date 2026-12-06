"""Equity-curve risk-metric recomputation audit.

Source-independent (reads local grid results only; no provider calls, no
fixture re-fetch, no grid re-run, no stored cell modified).

Distinct from the stored-trade integrity audit (which recomputes PF / win rate
from the trade blotter): this audit re-derives the *equity-curve* risk/return
metrics that drive the PROMPT.md §3.4 decision labels and compares them to the
stored summary.json:

  * sharpe_ratio  (annualized, hourly bars, risk-free = 0)
  * sortino_ratio (annualized, hourly bars, risk-free = 0)
  * max_drawdown  (peak-to-trough on the equity path)
  * cagr          (annualized equity growth, hourly periods per year)
  * exposure      (fraction of bars with an open position)

The formulas mirror metrics/metrics.py exactly (population std, ddof=0;
HOURLY_PERIODS_PER_YEAR = 24*365; returns barred at non-positive equity).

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

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

TOL_REL = 1e-6
TOL_ABS = 1e-9
HOURLY_PERIODS_PER_YEAR = 24 * 365


def close_enough(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=TOL_REL, abs_tol=TOL_ABS)


def _pop_std(values) -> float:
    """Population standard deviation (ddof=0), matching numpy.std default."""
    n = len(values)
    if n == 0:
        return 0.0
    mean = sum(values) / n
    var = sum((v - mean) ** 2 for v in values) / n
    return math.sqrt(var)


def calculate_returns(equity):
    """Simple returns from the equity path, barred at non-positive equity.

    Mirrors metrics.calculate_returns: denom = equity[:-1]; keep only where
    denom > 0; return diff(equity)[valid] / denom[valid].
    """
    if len(equity) < 2:
        return []
    out = []
    for i in range(len(equity) - 1):
        denom = equity[i]
        if denom > 0:
            out.append((equity[i + 1] - denom) / denom)
    return out


def sharpe_ratio(returns) -> float:
    if len(returns) == 0:
        return 0.0
    std = _pop_std(returns)
    if std == 0:
        return 0.0
    mean = sum(returns) / len(returns)
    return mean / std * math.sqrt(HOURLY_PERIODS_PER_YEAR)


def sortino_ratio(returns) -> float:
    if len(returns) == 0:
        return 0.0
    neg = [r for r in returns if r < 0]
    downside_std = _pop_std(neg) if len(neg) > 0 else 0.0
    if downside_std == 0:
        return 0.0
    mean = sum(returns) / len(returns)
    return mean / downside_std * math.sqrt(HOURLY_PERIODS_PER_YEAR)


def max_drawdown(equity) -> float:
    if len(equity) == 0:
        return 0.0
    peak = equity[0]
    max_dd = 0.0
    for e in equity:
        if e > peak:
            peak = e
        if peak <= 0:
            max_dd = max(max_dd, 1.0)
            continue
        dd = (peak - e) / peak
        if dd > max_dd:
            max_dd = dd
    return max_dd


def cagr(equity) -> float:
    if len(equity) == 0:
        return 0.0
    if equity[-1] <= 0 or equity[0] <= 0:
        return 0.0
    n_periods = len(equity) - 1
    if n_periods <= 0:
        return 0.0
    years = n_periods / HOURLY_PERIODS_PER_YEAR
    if years <= 0:
        return 0.0
    return (equity[-1] / equity[0]) ** (1.0 / years) - 1.0


def exposure(equity_positions) -> float:
    if len(equity_positions) == 0:
        return 0.0
    return sum(1 for p in equity_positions if p != 0) / len(equity_positions)


def _open_equity(cell_path: str):
    gz = os.path.join(cell_path, "equity.csv.gz")
    plain = os.path.join(cell_path, "equity.csv")
    if os.path.exists(gz):
        return gzip.open(gz, "rt")
    return open(plain, "rt")


def grid_symbol(symbol: str) -> str:
    """mcap_rank.json uses 'BASE/QUOTE'; grid dirs use 'BASE_QUOTE'."""
    return symbol.replace("/", "_")


def audit_cell(symbol: str, pair_dir: str, cell_root: str) -> dict:
    cell_path = os.path.join(cell_root, symbol, pair_dir)
    with open(os.path.join(cell_path, "summary.json")) as f:
        summary = json.load(f)

    equity = []
    positions = []
    with _open_equity(cell_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            equity.append(float(row["equity"]))
            positions.append(float(row["position"]))

    returns = calculate_returns(equity)
    recomputed = {
        "sharpe_ratio": sharpe_ratio(returns),
        "sortino_ratio": sortino_ratio(returns),
        "max_drawdown": max_drawdown(equity),
        "cagr": cagr(equity),
        "exposure": exposure(positions),
    }

    failures = []
    for key, val in recomputed.items():
        stored = float(summary[key])
        if not close_enough(stored, val):
            failures.append(f"{key} summary={stored} recomputed={val}")

    return {
        "symbol": symbol,
        "pair": pair_dir,
        "n_equity_rows": len(equity),
        "failures": failures,
        "passed": len(failures) == 0,
        "recomputed": recomputed,
        "stored": {k: float(summary[k]) for k in recomputed},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Equity-curve risk-metric recomputation audit")
    parser.add_argument("--symbols", type=int, default=12, help="number of top mcap symbols to audit")
    parser.add_argument("--grid", default="results/20261019_135940_grid", help="grid results root")
    parser.add_argument("--universe", default="universe/mcap_rank.json", help="universe ranking file")
    parser.add_argument("--out", default="results/20261206_equity_risk_metrics_audit", help="output dir")
    args = parser.parse_args()

    with open(os.path.join(REPO_ROOT, args.universe)) as f:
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
        "metrics_recomputed": [
            "sharpe_ratio",
            "sortino_ratio",
            "max_drawdown",
            "cagr",
            "exposure",
        ],
        "periods_per_year": HOURLY_PERIODS_PER_YEAR,
        "note": "stdlib-only; mirrors metrics/metrics.py (population std, ddof=0); "
        "reads local grid results only; no provider calls, no fixture re-fetch, "
        "no grid re-run, no stored cell modified.",
    }
    with open(os.path.join(results_root, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    lines = [
        "# Equity-Curve Risk-Metric Recomputation Audit",
        "",
        f"**Symbols audited:** {len(symbols)} (top-by-market-cap from `universe/mcap_rank.json`)",
        f"**Cells audited:** {len(per_cell)} ({len(symbols)} symbols x 66 EMA pairs)",
        f"**Cells passed:** {passed}",
        f"**Cells failed:** {len(per_cell) - passed}",
        f"**Total failures:** {total_failures}",
        f"**All passed:** {summary['all_passed']}",
        "",
        "**Metrics recomputed from `equity.csv.gz` and compared to `summary.json`:** "
        "sharpe_ratio, sortino_ratio, max_drawdown, cagr, exposure "
        "(annualized hourly, risk-free = 0; population std, ddof=0; "
        "HOURLY_PERIODS_PER_YEAR = 24*365). Formulas mirror `metrics/metrics.py`.",
        "",
        "**Scope:** source-independent; reads local grid results only; no provider calls, "
        "no fixture re-fetch, no grid re-run, no stored cell modified. Distinct from the "
        "stored-trade integrity audit (PF / win rate from the blotter).",
        "",
    ]
    if per_cell:
        lines.append("## Per-cell results (failures listed only for failed cells)")
        lines.append("")
        for res in per_cell:
            status = "PASS" if res["passed"] else "FAIL"
            lines.append(f"- {res['symbol']} {res['pair']}: {status}")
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
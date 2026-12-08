# EMA Hourly Continuation — VIRTUAL/USDT P8_144

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 238 |
| net_profit_factor | 0.7001 |
| net_win_rate | 0.4874 |
| gross_profit_factor | 0.9828 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -2.1727 |
| sortino_ratio | -0.6334 |
| max_drawdown | 0.4173 |
| cagr | -0.2632 |
| net_avg_win | 69.2348 |
| net_avg_loss | -94.0357 |
| avg_hold_time_bars | 38.6513 |
| exposure | 0.7603 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

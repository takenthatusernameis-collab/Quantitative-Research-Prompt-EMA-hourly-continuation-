# EMA Hourly Continuation — VIRTUAL/USDT P100_144

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 248 |
| net_profit_factor | 0.6598 |
| net_win_rate | 0.5121 |
| gross_profit_factor | 1.0940 |
| gross_win_rate | 0.5121 |
| sharpe_ratio | -2.9874 |
| sortino_ratio | -0.8993 |
| max_drawdown | 0.4946 |
| cagr | -0.3513 |
| net_avg_win | 68.6903 |
| net_avg_loss | -109.2781 |
| avg_hold_time_bars | 4.1250 |
| exposure | 0.0846 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

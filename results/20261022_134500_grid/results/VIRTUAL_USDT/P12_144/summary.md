# EMA Hourly Continuation — VIRTUAL/USDT P12_144

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 266 |
| net_profit_factor | 0.7721 |
| net_win_rate | 0.5150 |
| gross_profit_factor | 1.0937 |
| gross_win_rate | 0.5263 |
| sharpe_ratio | -1.6490 |
| sortino_ratio | -0.5124 |
| max_drawdown | 0.3378 |
| cagr | -0.2185 |
| net_avg_win | 71.3604 |
| net_avg_loss | -98.1579 |
| avg_hold_time_bars | 29.1541 |
| exposure | 0.6410 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — NAKA/USDT P12_50

**Symbol:** NAKA/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 524 |
| net_profit_factor | 0.5011 |
| net_win_rate | 0.4389 |
| gross_profit_factor | 0.8972 |
| gross_win_rate | 0.4656 |
| sharpe_ratio | -7.2621 |
| sortino_ratio | -3.1138 |
| max_drawdown | 0.8973 |
| cagr | -0.7985 |
| net_avg_win | 38.7953 |
| net_avg_loss | -60.5729 |
| avg_hold_time_bars | 8.1126 |
| exposure | 0.3543 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

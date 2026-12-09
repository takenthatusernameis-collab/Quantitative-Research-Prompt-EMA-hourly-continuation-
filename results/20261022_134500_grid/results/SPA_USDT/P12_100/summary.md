# EMA Hourly Continuation — SPA/USDT P12_100

**Symbol:** SPA/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 397 |
| net_profit_factor | 0.4313 |
| net_win_rate | 0.4156 |
| gross_profit_factor | 0.7092 |
| gross_win_rate | 0.4207 |
| sharpe_ratio | -6.5062 |
| sortino_ratio | -2.4658 |
| max_drawdown | 0.8086 |
| cagr | -0.6973 |
| net_avg_win | 37.0127 |
| net_avg_loss | -61.0400 |
| avg_hold_time_bars | 14.8489 |
| exposure | 0.4913 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

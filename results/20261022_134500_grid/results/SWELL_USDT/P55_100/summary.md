# EMA Hourly Continuation — SWELL/USDT P55_100

**Symbol:** SWELL/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 394 |
| net_profit_factor | 0.4913 |
| net_win_rate | 0.4086 |
| gross_profit_factor | 0.7827 |
| gross_win_rate | 0.4188 |
| sharpe_ratio | -6.7581 |
| sortino_ratio | -2.5602 |
| max_drawdown | 0.8357 |
| cagr | -0.7113 |
| net_avg_win | 49.0511 |
| net_avg_loss | -68.9834 |
| avg_hold_time_bars | 5.4975 |
| exposure | 0.1805 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

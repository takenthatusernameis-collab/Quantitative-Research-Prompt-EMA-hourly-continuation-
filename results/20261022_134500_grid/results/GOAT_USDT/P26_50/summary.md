# EMA Hourly Continuation — GOAT/USDT P26_50

**Symbol:** GOAT/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 549 |
| net_profit_factor | 0.3467 |
| net_win_rate | 0.3789 |
| gross_profit_factor | 0.6456 |
| gross_win_rate | 0.4044 |
| sharpe_ratio | -9.8436 |
| sortino_ratio | -4.4283 |
| max_drawdown | 0.9494 |
| cagr | -0.8834 |
| net_avg_win | 24.2034 |
| net_avg_loss | -42.5815 |
| avg_hold_time_bars | 4.0729 |
| exposure | 0.1848 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

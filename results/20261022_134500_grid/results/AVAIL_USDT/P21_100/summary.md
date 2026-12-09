# EMA Hourly Continuation — AVAIL/USDT P21_100

**Symbol:** AVAIL/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 436 |
| net_profit_factor | 0.3999 |
| net_win_rate | 0.3968 |
| gross_profit_factor | 0.6441 |
| gross_win_rate | 0.4083 |
| sharpe_ratio | -7.8632 |
| sortino_ratio | -3.1096 |
| max_drawdown | 0.8871 |
| cagr | -0.7885 |
| net_avg_win | 33.9365 |
| net_avg_loss | -55.8182 |
| avg_hold_time_bars | 10.6835 |
| exposure | 0.3882 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

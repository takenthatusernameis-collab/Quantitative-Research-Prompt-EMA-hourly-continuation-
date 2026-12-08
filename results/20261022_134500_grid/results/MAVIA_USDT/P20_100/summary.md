# EMA Hourly Continuation — MAVIA/USDT P20_100

**Symbol:** MAVIA/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 411 |
| net_profit_factor | 0.5454 |
| net_win_rate | 0.4477 |
| gross_profit_factor | 0.8279 |
| gross_win_rate | 0.4501 |
| sharpe_ratio | -5.4069 |
| sortino_ratio | -2.0803 |
| max_drawdown | 0.7716 |
| cagr | -0.6388 |
| net_avg_win | 49.0339 |
| net_avg_loss | -72.8777 |
| avg_hold_time_bars | 13.6934 |
| exposure | 0.4690 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

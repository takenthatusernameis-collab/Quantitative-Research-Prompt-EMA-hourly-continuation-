# EMA Hourly Continuation — BANANA/USDT P20_100

**Symbol:** BANANA/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 357 |
| net_profit_factor | 0.7057 |
| net_win_rate | 0.5042 |
| gross_profit_factor | 1.0602 |
| gross_win_rate | 0.5098 |
| sharpe_ratio | -3.0685 |
| sortino_ratio | -1.1059 |
| max_drawdown | 0.5832 |
| cagr | -0.4076 |
| net_avg_win | 68.5476 |
| net_avg_loss | -98.7871 |
| avg_hold_time_bars | 15.3025 |
| exposure | 0.4516 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

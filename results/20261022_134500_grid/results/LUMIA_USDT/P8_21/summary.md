# EMA Hourly Continuation — LUMIA/USDT P8_21

**Symbol:** LUMIA/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 726 |
| net_profit_factor | 0.4211 |
| net_win_rate | 0.4187 |
| gross_profit_factor | 0.7841 |
| gross_win_rate | 0.4325 |
| sharpe_ratio | -9.8623 |
| sortino_ratio | -5.0429 |
| max_drawdown | 0.9698 |
| cagr | -0.9176 |
| net_avg_win | 23.1692 |
| net_avg_loss | -39.6329 |
| avg_hold_time_bars | 6.6942 |
| exposure | 0.4017 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

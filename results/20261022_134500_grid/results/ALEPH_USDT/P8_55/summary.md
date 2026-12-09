# EMA Hourly Continuation — ALEPH/USDT P8_55

**Symbol:** ALEPH/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 499 |
| net_profit_factor | 0.4754 |
| net_win_rate | 0.4329 |
| gross_profit_factor | 0.7502 |
| gross_win_rate | 0.4409 |
| sharpe_ratio | -6.7639 |
| sortino_ratio | -2.8625 |
| max_drawdown | 0.8554 |
| cagr | -0.7532 |
| net_avg_win | 35.7871 |
| net_avg_loss | -57.4531 |
| avg_hold_time_bars | 10.2024 |
| exposure | 0.4243 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

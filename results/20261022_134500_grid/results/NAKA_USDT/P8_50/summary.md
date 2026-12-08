# EMA Hourly Continuation — NAKA/USDT P8_50

**Symbol:** NAKA/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 541 |
| net_profit_factor | 0.4743 |
| net_win_rate | 0.4270 |
| gross_profit_factor | 0.8013 |
| gross_win_rate | 0.4399 |
| sharpe_ratio | -7.7140 |
| sortino_ratio | -3.3568 |
| max_drawdown | 0.9143 |
| cagr | -0.8236 |
| net_avg_win | 35.4329 |
| net_avg_loss | -55.6664 |
| avg_hold_time_bars | 10.2218 |
| exposure | 0.4608 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

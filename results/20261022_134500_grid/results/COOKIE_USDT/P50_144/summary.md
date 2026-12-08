# EMA Hourly Continuation — COOKIE/USDT P50_144

**Symbol:** COOKIE/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 267 |
| net_profit_factor | 0.5539 |
| net_win_rate | 0.4457 |
| gross_profit_factor | 0.8411 |
| gross_win_rate | 0.4532 |
| sharpe_ratio | -4.1465 |
| sortino_ratio | -1.2840 |
| max_drawdown | 0.5926 |
| cagr | -0.4623 |
| net_avg_win | 59.7445 |
| net_avg_loss | -86.7195 |
| avg_hold_time_bars | 12.6255 |
| exposure | 0.2809 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

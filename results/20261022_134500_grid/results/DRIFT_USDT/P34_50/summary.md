# EMA Hourly Continuation — DRIFT/USDT P34_50

**Symbol:** DRIFT/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 450 |
| net_profit_factor | 0.4007 |
| net_win_rate | 0.3956 |
| gross_profit_factor | 0.7548 |
| gross_win_rate | 0.4178 |
| sharpe_ratio | -8.5293 |
| sortino_ratio | -3.4885 |
| max_drawdown | 0.9069 |
| cagr | -0.8208 |
| net_avg_win | 34.0025 |
| net_avg_loss | -55.5281 |
| avg_hold_time_bars | 3.1467 |
| exposure | 0.1180 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

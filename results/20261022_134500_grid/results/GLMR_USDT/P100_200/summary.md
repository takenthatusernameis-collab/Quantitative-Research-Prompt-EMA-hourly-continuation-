# EMA Hourly Continuation — GLMR/USDT P100_200

**Symbol:** GLMR/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 244 |
| net_profit_factor | 0.4960 |
| net_win_rate | 0.4139 |
| gross_profit_factor | 0.7544 |
| gross_win_rate | 0.4180 |
| sharpe_ratio | -4.6202 |
| sortino_ratio | -1.3663 |
| max_drawdown | 0.5949 |
| cagr | -0.4830 |
| net_avg_win | 57.9587 |
| net_avg_loss | -82.5347 |
| avg_hold_time_bars | 11.8689 |
| exposure | 0.2413 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

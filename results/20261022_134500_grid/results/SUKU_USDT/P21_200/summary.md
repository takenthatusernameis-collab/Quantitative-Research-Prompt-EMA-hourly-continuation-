# EMA Hourly Continuation — SUKU/USDT P21_200

**Symbol:** SUKU/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 508 |
| net_profit_factor | 0.6380 |
| net_win_rate | 0.4488 |
| gross_profit_factor | 0.8928 |
| gross_win_rate | 0.4508 |
| sharpe_ratio | -3.7891 |
| sortino_ratio | -1.1985 |
| max_drawdown | 0.7679 |
| cagr | -0.4333 |
| net_avg_win | 58.7412 |
| net_avg_loss | -74.9689 |
| avg_hold_time_bars | 23.0394 |
| exposure | 0.5320 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

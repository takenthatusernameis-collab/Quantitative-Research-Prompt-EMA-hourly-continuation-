# EMA Hourly Continuation — PORTAL/USDT P50_100

**Symbol:** PORTAL/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 411 |
| net_profit_factor | 0.5360 |
| net_win_rate | 0.4550 |
| gross_profit_factor | 0.8473 |
| gross_win_rate | 0.4647 |
| sharpe_ratio | -5.1452 |
| sortino_ratio | -2.0032 |
| max_drawdown | 0.7364 |
| cagr | -0.6121 |
| net_avg_win | 44.8954 |
| net_avg_loss | -69.9233 |
| avg_hold_time_bars | 5.7421 |
| exposure | 0.1967 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

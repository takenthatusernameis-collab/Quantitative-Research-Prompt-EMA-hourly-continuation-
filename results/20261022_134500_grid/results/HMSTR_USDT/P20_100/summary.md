# EMA Hourly Continuation — HMSTR/USDT P20_100

**Symbol:** HMSTR/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 382 |
| net_profit_factor | 0.5714 |
| net_win_rate | 0.4764 |
| gross_profit_factor | 0.9464 |
| gross_win_rate | 0.4895 |
| sharpe_ratio | -4.5294 |
| sortino_ratio | -1.6840 |
| max_drawdown | 0.7023 |
| cagr | -0.5580 |
| net_avg_win | 49.3033 |
| net_avg_loss | -78.5229 |
| avg_hold_time_bars | 14.0340 |
| exposure | 0.4467 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

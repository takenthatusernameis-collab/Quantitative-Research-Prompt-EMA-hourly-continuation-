# EMA Hourly Continuation — SWELL/USDT P26_200

**Symbol:** SWELL/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 297 |
| net_profit_factor | 0.5566 |
| net_win_rate | 0.4242 |
| gross_profit_factor | 0.7617 |
| gross_win_rate | 0.4276 |
| sharpe_ratio | -4.4290 |
| sortino_ratio | -1.4465 |
| max_drawdown | 0.6499 |
| cagr | -0.4967 |
| net_avg_win | 60.7286 |
| net_avg_loss | -80.3956 |
| avg_hold_time_bars | 22.3636 |
| exposure | 0.5535 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

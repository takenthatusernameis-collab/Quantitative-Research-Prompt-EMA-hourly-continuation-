# EMA Hourly Continuation — COOKIE/USDT P21_50

**Symbol:** COOKIE/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 534 |
| net_profit_factor | 0.4287 |
| net_win_rate | 0.4213 |
| gross_profit_factor | 0.7691 |
| gross_win_rate | 0.4382 |
| sharpe_ratio | -8.2587 |
| sortino_ratio | -3.6279 |
| max_drawdown | 0.9158 |
| cagr | -0.8340 |
| net_avg_win | 30.5065 |
| net_avg_loss | -51.8101 |
| avg_hold_time_bars | 4.9663 |
| exposure | 0.2210 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

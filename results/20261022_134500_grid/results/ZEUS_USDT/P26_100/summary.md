# EMA Hourly Continuation — ZEUS/USDT P26_100

**Symbol:** ZEUS/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 569 |
| net_profit_factor | 0.5289 |
| net_win_rate | 0.3691 |
| gross_profit_factor | 0.7422 |
| gross_win_rate | 0.3726 |
| sharpe_ratio | -8.6045 |
| sortino_ratio | -3.8883 |
| max_drawdown | 0.9312 |
| cagr | -0.8469 |
| net_avg_win | 49.3668 |
| net_avg_loss | -54.6014 |
| avg_hold_time_bars | 6.4728 |
| exposure | 0.3069 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

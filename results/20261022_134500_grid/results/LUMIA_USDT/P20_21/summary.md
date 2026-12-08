# EMA Hourly Continuation — LUMIA/USDT P20_21

**Symbol:** LUMIA/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 604 |
| net_profit_factor | 0.1630 |
| net_win_rate | 0.3113 |
| gross_profit_factor | 0.5533 |
| gross_win_rate | 0.3808 |
| sharpe_ratio | -15.1047 |
| sortino_ratio | -7.3432 |
| max_drawdown | 0.9960 |
| cagr | -0.9813 |
| net_avg_win | 10.3174 |
| net_avg_loss | -28.6028 |
| avg_hold_time_bars | 5.5530 |
| exposure | 0.2772 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

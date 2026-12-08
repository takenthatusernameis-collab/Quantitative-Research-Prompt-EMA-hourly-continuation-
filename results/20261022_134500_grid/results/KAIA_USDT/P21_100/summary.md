# EMA Hourly Continuation — KAIA/USDT P21_100

**Symbol:** KAIA/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 359 |
| net_profit_factor | 0.3603 |
| net_win_rate | 0.3955 |
| gross_profit_factor | 0.7126 |
| gross_win_rate | 0.4095 |
| sharpe_ratio | -7.6389 |
| sortino_ratio | -2.7319 |
| max_drawdown | 0.8609 |
| cagr | -0.7571 |
| net_avg_win | 34.0530 |
| net_avg_loss | -61.8395 |
| avg_hold_time_bars | 14.7187 |
| exposure | 0.4367 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

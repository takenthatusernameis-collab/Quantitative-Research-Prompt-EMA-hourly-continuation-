# EMA Hourly Continuation — KAIA/USDT P8_21

**Symbol:** KAIA/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 835 |
| net_profit_factor | 0.3234 |
| net_win_rate | 0.4156 |
| gross_profit_factor | 0.9364 |
| gross_win_rate | 0.4563 |
| sharpe_ratio | -12.8810 |
| sortino_ratio | -7.1477 |
| max_drawdown | 0.9936 |
| cagr | -0.9740 |
| net_avg_win | 13.6881 |
| net_avg_loss | -30.0921 |
| avg_hold_time_bars | 3.7964 |
| exposure | 0.2620 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — KAIA/USDT P34_50

**Symbol:** KAIA/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 489 |
| net_profit_factor | 0.2798 |
| net_win_rate | 0.3967 |
| gross_profit_factor | 0.9304 |
| gross_win_rate | 0.4519 |
| sharpe_ratio | -10.8590 |
| sortino_ratio | -4.6345 |
| max_drawdown | 0.9652 |
| cagr | -0.9105 |
| net_avg_win | 19.3134 |
| net_avg_loss | -45.3903 |
| avg_hold_time_bars | 3.2270 |
| exposure | 0.1304 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

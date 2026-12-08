# EMA Hourly Continuation — KAIA/USDT P26_34

**Symbol:** KAIA/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 582 |
| net_profit_factor | 0.2167 |
| net_win_rate | 0.3643 |
| gross_profit_factor | 0.7697 |
| gross_win_rate | 0.4296 |
| sharpe_ratio | -13.8054 |
| sortino_ratio | -6.6225 |
| max_drawdown | 0.9924 |
| cagr | -0.9697 |
| net_avg_win | 12.9423 |
| net_avg_loss | -34.2261 |
| avg_hold_time_bars | 2.7182 |
| exposure | 0.1308 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

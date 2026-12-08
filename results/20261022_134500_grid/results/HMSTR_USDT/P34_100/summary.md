# EMA Hourly Continuation — HMSTR/USDT P34_100

**Symbol:** HMSTR/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 414 |
| net_profit_factor | 0.5187 |
| net_win_rate | 0.4517 |
| gross_profit_factor | 0.9047 |
| gross_win_rate | 0.4710 |
| sharpe_ratio | -5.9017 |
| sortino_ratio | -2.2968 |
| max_drawdown | 0.7909 |
| cagr | -0.6729 |
| net_avg_win | 45.1634 |
| net_avg_loss | -71.7255 |
| avg_hold_time_bars | 7.5338 |
| exposure | 0.2599 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

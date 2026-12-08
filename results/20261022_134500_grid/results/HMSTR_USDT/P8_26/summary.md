# EMA Hourly Continuation — HMSTR/USDT P8_26

**Symbol:** HMSTR/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 911 |
| net_profit_factor | 0.3605 |
| net_win_rate | 0.3985 |
| gross_profit_factor | 0.7401 |
| gross_win_rate | 0.4182 |
| sharpe_ratio | -13.1013 |
| sortino_ratio | -7.5383 |
| max_drawdown | 0.9952 |
| cagr | -0.9791 |
| net_avg_win | 15.4546 |
| net_avg_loss | -28.3941 |
| avg_hold_time_bars | 3.3732 |
| exposure | 0.2561 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

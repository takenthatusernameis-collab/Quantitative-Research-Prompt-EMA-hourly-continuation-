# EMA Hourly Continuation — MAVIA/USDT P12_26

**Symbol:** MAVIA/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 860 |
| net_profit_factor | 0.3612 |
| net_win_rate | 0.4047 |
| gross_profit_factor | 0.7339 |
| gross_win_rate | 0.4314 |
| sharpe_ratio | -12.1754 |
| sortino_ratio | -6.8526 |
| max_drawdown | 0.9913 |
| cagr | -0.9678 |
| net_avg_win | 16.1030 |
| net_avg_loss | -30.2996 |
| avg_hold_time_bars | 3.3070 |
| exposure | 0.2370 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

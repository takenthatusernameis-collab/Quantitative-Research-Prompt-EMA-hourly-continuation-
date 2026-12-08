# EMA Hourly Continuation — MAVIA/USDT P8_20

**Symbol:** MAVIA/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1035 |
| net_profit_factor | 0.3667 |
| net_win_rate | 0.3990 |
| gross_profit_factor | 0.7406 |
| gross_win_rate | 0.4300 |
| sharpe_ratio | -13.9336 |
| sortino_ratio | -8.5561 |
| max_drawdown | 0.9974 |
| cagr | -0.9869 |
| net_avg_win | 13.9809 |
| net_avg_loss | -25.3181 |
| avg_hold_time_bars | 2.9585 |
| exposure | 0.2552 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GIGA/USDT P100_200

**Symbol:** GIGA/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 218 |
| net_profit_factor | 0.6074 |
| net_win_rate | 0.4587 |
| gross_profit_factor | 0.8708 |
| gross_win_rate | 0.4587 |
| sharpe_ratio | -3.1564 |
| sortino_ratio | -0.8873 |
| max_drawdown | 0.4730 |
| cagr | -0.3430 |
| net_avg_win | 68.0835 |
| net_avg_loss | -94.9966 |
| avg_hold_time_bars | 10.1468 |
| exposure | 0.1828 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

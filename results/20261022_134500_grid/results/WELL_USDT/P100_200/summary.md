# EMA Hourly Continuation — WELL/USDT P100_200

**Symbol:** WELL/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 184 |
| net_profit_factor | 0.4126 |
| net_win_rate | 0.3641 |
| gross_profit_factor | 0.6549 |
| gross_win_rate | 0.3859 |
| sharpe_ratio | -5.0748 |
| sortino_ratio | -1.3172 |
| max_drawdown | 0.5949 |
| cagr | -0.4660 |
| net_avg_win | 60.4498 |
| net_avg_loss | -83.8969 |
| avg_hold_time_bars | 12.8641 |
| exposure | 0.1973 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

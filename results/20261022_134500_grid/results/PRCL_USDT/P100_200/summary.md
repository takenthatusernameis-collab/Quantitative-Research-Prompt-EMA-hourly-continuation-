# EMA Hourly Continuation — PRCL/USDT P100_200

**Symbol:** PRCL/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.4598 |
| net_win_rate | 0.3819 |
| gross_profit_factor | 0.6917 |
| gross_win_rate | 0.3948 |
| sharpe_ratio | -6.3461 |
| sortino_ratio | -2.1141 |
| max_drawdown | 0.7625 |
| cagr | -0.6407 |
| net_avg_win | 54.5890 |
| net_avg_loss | -73.3461 |
| avg_hold_time_bars | 8.0809 |
| exposure | 0.2064 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

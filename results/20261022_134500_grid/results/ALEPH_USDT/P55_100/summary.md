# EMA Hourly Continuation — ALEPH/USDT P55_100

**Symbol:** ALEPH/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 303 |
| net_profit_factor | 0.4620 |
| net_win_rate | 0.4653 |
| gross_profit_factor | 0.8997 |
| gross_win_rate | 0.4818 |
| sharpe_ratio | -5.2561 |
| sortino_ratio | -1.7422 |
| max_drawdown | 0.6912 |
| cagr | -0.5725 |
| net_avg_win | 41.8974 |
| net_avg_loss | -78.9239 |
| avg_hold_time_bars | 6.9901 |
| exposure | 0.1765 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

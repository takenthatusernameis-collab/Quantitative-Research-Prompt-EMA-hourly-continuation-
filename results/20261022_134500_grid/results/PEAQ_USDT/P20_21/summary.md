# EMA Hourly Continuation — PEAQ/USDT P20_21

**Symbol:** PEAQ/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 594 |
| net_profit_factor | 0.2295 |
| net_win_rate | 0.3232 |
| gross_profit_factor | 0.7089 |
| gross_win_rate | 0.3838 |
| sharpe_ratio | -15.0805 |
| sortino_ratio | -7.2956 |
| max_drawdown | 0.9965 |
| cagr | -0.9834 |
| net_avg_win | 15.4597 |
| net_avg_loss | -32.1687 |
| avg_hold_time_bars | 2.2088 |
| exposure | 0.1093 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

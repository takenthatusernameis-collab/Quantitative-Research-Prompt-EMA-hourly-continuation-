# EMA Hourly Continuation — PORTAL/USDT P100_200

**Symbol:** PORTAL/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.6780 |
| net_win_rate | 0.4938 |
| gross_profit_factor | 0.9863 |
| gross_win_rate | 0.4979 |
| sharpe_ratio | -2.4970 |
| sortino_ratio | -0.7514 |
| max_drawdown | 0.4064 |
| cagr | -0.2935 |
| net_avg_win | 66.4457 |
| net_avg_loss | -95.6109 |
| avg_hold_time_bars | 9.2305 |
| exposure | 0.1869 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

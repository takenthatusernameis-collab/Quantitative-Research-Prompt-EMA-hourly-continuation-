# EMA Hourly Continuation — WELL/USDT P12_21

**Symbol:** WELL/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 677 |
| net_profit_factor | 0.3285 |
| net_win_rate | 0.4092 |
| gross_profit_factor | 0.8418 |
| gross_win_rate | 0.4476 |
| sharpe_ratio | -11.0404 |
| sortino_ratio | -5.5345 |
| max_drawdown | 0.9777 |
| cagr | -0.9377 |
| net_avg_win | 17.2623 |
| net_avg_loss | -36.3956 |
| avg_hold_time_bars | 3.7858 |
| exposure | 0.2136 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

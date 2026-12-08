# EMA Hourly Continuation — XRD/USDT P50_100

**Symbol:** XRD/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 307 |
| net_profit_factor | 0.3352 |
| net_win_rate | 0.3909 |
| gross_profit_factor | 0.5987 |
| gross_win_rate | 0.3941 |
| sharpe_ratio | -6.7076 |
| sortino_ratio | -2.2126 |
| max_drawdown | 0.7977 |
| cagr | -0.6809 |
| net_avg_win | 33.2254 |
| net_avg_loss | -63.6109 |
| avg_hold_time_bars | 8.1531 |
| exposure | 0.2086 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

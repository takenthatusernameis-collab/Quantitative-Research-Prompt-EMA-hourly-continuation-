# EMA Hourly Continuation — PEAQ/USDT P55_100

**Symbol:** PEAQ/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 311 |
| net_profit_factor | 0.5637 |
| net_win_rate | 0.4662 |
| gross_profit_factor | 0.8801 |
| gross_win_rate | 0.4823 |
| sharpe_ratio | -4.0047 |
| sortino_ratio | -1.3501 |
| max_drawdown | 0.6277 |
| cagr | -0.4760 |
| net_avg_win | 52.3518 |
| net_avg_loss | -81.1160 |
| avg_hold_time_bars | 5.5338 |
| exposure | 0.1434 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

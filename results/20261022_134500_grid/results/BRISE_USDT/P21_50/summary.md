# EMA Hourly Continuation — BRISE/USDT P21_50

**Symbol:** BRISE/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 678 |
| net_profit_factor | 0.2909 |
| net_win_rate | 0.3024 |
| gross_profit_factor | 0.5039 |
| gross_win_rate | 0.3024 |
| sharpe_ratio | -13.4713 |
| sortino_ratio | -6.8034 |
| max_drawdown | 0.9879 |
| cagr | -0.9598 |
| net_avg_win | 19.7685 |
| net_avg_loss | -29.4503 |
| avg_hold_time_bars | 3.5988 |
| exposure | 0.2033 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

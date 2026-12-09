# EMA Hourly Continuation — PRCL/USDT P50_100

**Symbol:** PRCL/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 445 |
| net_profit_factor | 0.5485 |
| net_win_rate | 0.4427 |
| gross_profit_factor | 0.9012 |
| gross_win_rate | 0.4539 |
| sharpe_ratio | -6.4188 |
| sortino_ratio | -2.5623 |
| max_drawdown | 0.8375 |
| cagr | -0.7142 |
| net_avg_win | 50.7403 |
| net_avg_loss | -73.4782 |
| avg_hold_time_bars | 4.8989 |
| exposure | 0.1802 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

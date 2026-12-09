# EMA Hourly Continuation — AVAIL/USDT P50_100

**Symbol:** AVAIL/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 360 |
| net_profit_factor | 0.3548 |
| net_win_rate | 0.3972 |
| gross_profit_factor | 0.7001 |
| gross_win_rate | 0.4278 |
| sharpe_ratio | -7.6015 |
| sortino_ratio | -2.7553 |
| max_drawdown | 0.8533 |
| cagr | -0.7463 |
| net_avg_win | 32.5861 |
| net_avg_loss | -60.5177 |
| avg_hold_time_bars | 7.1556 |
| exposure | 0.2147 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

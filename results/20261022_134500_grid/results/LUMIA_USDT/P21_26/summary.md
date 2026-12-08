# EMA Hourly Continuation — LUMIA/USDT P21_26

**Symbol:** LUMIA/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 598 |
| net_profit_factor | 0.2146 |
| net_win_rate | 0.3662 |
| gross_profit_factor | 0.5871 |
| gross_win_rate | 0.4030 |
| sharpe_ratio | -12.6334 |
| sortino_ratio | -5.9956 |
| max_drawdown | 0.9862 |
| cagr | -0.9548 |
| net_avg_win | 12.3005 |
| net_avg_loss | -33.1266 |
| avg_hold_time_bars | 5.7726 |
| exposure | 0.2853 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

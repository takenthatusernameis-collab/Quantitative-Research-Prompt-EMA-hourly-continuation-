# EMA Hourly Continuation — DENT/USDT P21_50

**Symbol:** DENT/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 733 |
| net_profit_factor | 0.3720 |
| net_win_rate | 0.3383 |
| gross_profit_factor | 0.6571 |
| gross_win_rate | 0.3492 |
| sharpe_ratio | -12.4291 |
| sortino_ratio | -6.4134 |
| max_drawdown | 0.9870 |
| cagr | -0.9576 |
| net_avg_win | 23.5728 |
| net_avg_loss | -32.4004 |
| avg_hold_time_bars | 4.0928 |
| exposure | 0.2500 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

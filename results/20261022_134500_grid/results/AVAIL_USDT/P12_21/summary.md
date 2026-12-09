# EMA Hourly Continuation — AVAIL/USDT P12_21

**Symbol:** AVAIL/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 747 |
| net_profit_factor | 0.1447 |
| net_win_rate | 0.3012 |
| gross_profit_factor | 0.5779 |
| gross_win_rate | 0.3601 |
| sharpe_ratio | -17.8399 |
| sortino_ratio | -9.8002 |
| max_drawdown | 0.9992 |
| cagr | -0.9947 |
| net_avg_win | 7.5104 |
| net_avg_loss | -22.3797 |
| avg_hold_time_bars | 3.4070 |
| exposure | 0.2121 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

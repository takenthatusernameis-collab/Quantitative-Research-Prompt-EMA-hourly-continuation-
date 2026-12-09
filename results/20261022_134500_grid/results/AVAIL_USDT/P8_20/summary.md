# EMA Hourly Continuation — AVAIL/USDT P8_20

**Symbol:** AVAIL/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 816 |
| net_profit_factor | 0.1970 |
| net_win_rate | 0.3272 |
| gross_profit_factor | 0.6666 |
| gross_win_rate | 0.3750 |
| sharpe_ratio | -17.2016 |
| sortino_ratio | -9.6920 |
| max_drawdown | 0.9991 |
| cagr | -0.9941 |
| net_avg_win | 9.1784 |
| net_avg_loss | -22.6627 |
| avg_hold_time_bars | 4.0797 |
| exposure | 0.2774 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

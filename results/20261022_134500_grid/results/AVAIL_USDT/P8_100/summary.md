# EMA Hourly Continuation — AVAIL/USDT P8_100

**Symbol:** AVAIL/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 451 |
| net_profit_factor | 0.3784 |
| net_win_rate | 0.3681 |
| gross_profit_factor | 0.5959 |
| gross_win_rate | 0.3769 |
| sharpe_ratio | -8.5554 |
| sortino_ratio | -3.4533 |
| max_drawdown | 0.9075 |
| cagr | -0.8165 |
| net_avg_win | 33.0736 |
| net_avg_loss | -50.9130 |
| avg_hold_time_bars | 15.9756 |
| exposure | 0.6004 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

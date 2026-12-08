# EMA Hourly Continuation — NPC/USDT P20_100

**Symbol:** NPC/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.6664 |
| net_win_rate | 0.4726 |
| gross_profit_factor | 0.9117 |
| gross_win_rate | 0.4778 |
| sharpe_ratio | -3.3495 |
| sortino_ratio | -1.2478 |
| max_drawdown | 0.5910 |
| cagr | -0.4505 |
| net_avg_win | 61.7788 |
| net_avg_loss | -83.0630 |
| avg_hold_time_bars | 11.3446 |
| exposure | 0.3621 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

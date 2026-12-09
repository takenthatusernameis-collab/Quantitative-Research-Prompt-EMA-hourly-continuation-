# EMA Hourly Continuation — AVAIL/USDT P12_26

**Symbol:** AVAIL/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 715 |
| net_profit_factor | 0.2118 |
| net_win_rate | 0.3399 |
| gross_profit_factor | 0.6374 |
| gross_win_rate | 0.3790 |
| sharpe_ratio | -15.5185 |
| sortino_ratio | -8.1552 |
| max_drawdown | 0.9972 |
| cagr | -0.9864 |
| net_avg_win | 11.0277 |
| net_avg_loss | -26.8048 |
| avg_hold_time_bars | 3.9678 |
| exposure | 0.2364 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

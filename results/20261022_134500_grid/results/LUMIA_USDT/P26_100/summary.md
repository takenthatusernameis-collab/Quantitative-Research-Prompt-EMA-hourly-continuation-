# EMA Hourly Continuation — LUMIA/USDT P26_100

**Symbol:** LUMIA/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 357 |
| net_profit_factor | 0.6569 |
| net_win_rate | 0.4902 |
| gross_profit_factor | 0.9663 |
| gross_win_rate | 0.4986 |
| sharpe_ratio | -3.0212 |
| sortino_ratio | -1.0918 |
| max_drawdown | 0.5533 |
| cagr | -0.3996 |
| net_avg_win | 55.3113 |
| net_avg_loss | -80.9673 |
| avg_hold_time_bars | 13.9160 |
| exposure | 0.4106 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

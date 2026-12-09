# EMA Hourly Continuation — SWELL/USDT P34_50

**Symbol:** SWELL/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 521 |
| net_profit_factor | 0.3200 |
| net_win_rate | 0.3589 |
| gross_profit_factor | 0.6692 |
| gross_win_rate | 0.3973 |
| sharpe_ratio | -10.7480 |
| sortino_ratio | -4.7418 |
| max_drawdown | 0.9617 |
| cagr | -0.9047 |
| net_avg_win | 24.1647 |
| net_avg_loss | -42.2735 |
| avg_hold_time_bars | 3.5106 |
| exposure | 0.1524 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

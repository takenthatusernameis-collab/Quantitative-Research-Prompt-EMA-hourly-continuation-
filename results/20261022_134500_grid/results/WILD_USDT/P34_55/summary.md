# EMA Hourly Continuation — WILD/USDT P34_55

**Symbol:** WILD/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 443 |
| net_profit_factor | 0.4975 |
| net_win_rate | 0.4153 |
| gross_profit_factor | 0.8694 |
| gross_win_rate | 0.4244 |
| sharpe_ratio | -7.2508 |
| sortino_ratio | -2.9165 |
| max_drawdown | 0.8637 |
| cagr | -0.7544 |
| net_avg_win | 45.9463 |
| net_avg_loss | -65.6103 |
| avg_hold_time_bars | 4.4605 |
| exposure | 0.1647 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

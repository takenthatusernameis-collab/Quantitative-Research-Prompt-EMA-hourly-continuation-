# EMA Hourly Continuation — PONKE/USDT P55_100

**Symbol:** PONKE/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 448 |
| net_profit_factor | 0.4526 |
| net_win_rate | 0.3884 |
| gross_profit_factor | 0.7743 |
| gross_win_rate | 0.4062 |
| sharpe_ratio | -7.9606 |
| sortino_ratio | -3.2042 |
| max_drawdown | 0.8833 |
| cagr | -0.7889 |
| net_avg_win | 41.9760 |
| net_avg_loss | -58.8926 |
| avg_hold_time_bars | 4.6652 |
| exposure | 0.1728 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

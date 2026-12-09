# EMA Hourly Continuation — WILD/USDT P8_100

**Symbol:** WILD/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 87 |
| net_profit_factor | 0.7864 |
| net_win_rate | 0.5287 |
| gross_profit_factor | 1.1189 |
| gross_win_rate | 0.5287 |
| sharpe_ratio | -0.9495 |
| sortino_ratio | -0.1706 |
| max_drawdown | 0.1980 |
| cagr | -0.0777 |
| net_avg_win | 83.9483 |
| net_avg_loss | -119.7630 |
| avg_hold_time_bars | 121.5172 |
| exposure | 0.8810 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

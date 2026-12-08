# EMA Hourly Continuation — COW/USDT P8_50

**Symbol:** COW/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 505 |
| net_profit_factor | 0.4878 |
| net_win_rate | 0.4495 |
| gross_profit_factor | 0.8183 |
| gross_win_rate | 0.4614 |
| sharpe_ratio | -6.0354 |
| sortino_ratio | -2.5647 |
| max_drawdown | 0.8231 |
| cagr | -0.7127 |
| net_avg_win | 34.4636 |
| net_avg_loss | -57.6868 |
| avg_hold_time_bars | 12.2990 |
| exposure | 0.5134 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

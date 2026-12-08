# EMA Hourly Continuation — ADX/USDT P55_100

**Symbol:** ADX/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 281 |
| net_profit_factor | 0.5867 |
| net_win_rate | 0.5374 |
| gross_profit_factor | 1.3506 |
| gross_win_rate | 0.5623 |
| sharpe_ratio | -3.7551 |
| sortino_ratio | -1.1908 |
| max_drawdown | 0.5652 |
| cagr | -0.4489 |
| net_avg_win | 52.4415 |
| net_avg_loss | -103.8269 |
| avg_hold_time_bars | 5.8470 |
| exposure | 0.1369 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

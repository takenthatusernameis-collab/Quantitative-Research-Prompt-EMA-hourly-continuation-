# EMA Hourly Continuation — GHX/USDT P55_100

**Symbol:** GHX/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 362 |
| net_profit_factor | 0.2262 |
| net_win_rate | 0.3343 |
| gross_profit_factor | 0.4542 |
| gross_win_rate | 0.3536 |
| sharpe_ratio | -9.7252 |
| sortino_ratio | -3.5786 |
| max_drawdown | 0.9181 |
| cagr | -0.8375 |
| net_avg_win | 22.1552 |
| net_avg_loss | -49.1728 |
| avg_hold_time_bars | 5.5442 |
| exposure | 0.1673 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

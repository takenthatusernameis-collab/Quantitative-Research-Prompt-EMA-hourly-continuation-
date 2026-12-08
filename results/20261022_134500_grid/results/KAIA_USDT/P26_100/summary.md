# EMA Hourly Continuation — KAIA/USDT P26_100

**Symbol:** KAIA/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 364 |
| net_profit_factor | 0.3614 |
| net_win_rate | 0.4011 |
| gross_profit_factor | 0.7098 |
| gross_win_rate | 0.4148 |
| sharpe_ratio | -7.7098 |
| sortino_ratio | -2.7566 |
| max_drawdown | 0.8703 |
| cagr | -0.7687 |
| net_avg_win | 33.6231 |
| net_avg_loss | -62.3156 |
| avg_hold_time_bars | 12.6044 |
| exposure | 0.3792 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

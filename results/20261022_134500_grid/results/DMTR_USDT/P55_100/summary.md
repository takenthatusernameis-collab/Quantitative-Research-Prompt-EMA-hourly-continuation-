# EMA Hourly Continuation — DMTR/USDT P55_100

**Symbol:** DMTR/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 267 |
| net_profit_factor | 0.4248 |
| net_win_rate | 0.4195 |
| gross_profit_factor | 0.7522 |
| gross_win_rate | 0.4345 |
| sharpe_ratio | -5.6075 |
| sortino_ratio | -1.7517 |
| max_drawdown | 0.7061 |
| cagr | -0.5762 |
| net_avg_win | 45.5948 |
| net_avg_loss | -77.5570 |
| avg_hold_time_bars | 6.3408 |
| exposure | 0.1411 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

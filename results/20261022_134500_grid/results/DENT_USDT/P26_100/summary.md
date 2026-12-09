# EMA Hourly Continuation — DENT/USDT P26_100

**Symbol:** DENT/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 563 |
| net_profit_factor | 0.4318 |
| net_win_rate | 0.3570 |
| gross_profit_factor | 0.6228 |
| gross_win_rate | 0.3606 |
| sharpe_ratio | -9.1542 |
| sortino_ratio | -4.1279 |
| max_drawdown | 0.9354 |
| cagr | -0.8627 |
| net_avg_win | 35.3229 |
| net_avg_loss | -45.4174 |
| avg_hold_time_bars | 7.6714 |
| exposure | 0.3599 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

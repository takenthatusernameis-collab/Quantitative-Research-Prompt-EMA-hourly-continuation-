# EMA Hourly Continuation — LRC/USDT P20_100

**Symbol:** LRC/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 512 |
| net_profit_factor | 0.4695 |
| net_win_rate | 0.4141 |
| gross_profit_factor | 0.7683 |
| gross_win_rate | 0.4219 |
| sharpe_ratio | -7.3355 |
| sortino_ratio | -3.1600 |
| max_drawdown | 0.8777 |
| cagr | -0.7814 |
| net_avg_win | 36.5392 |
| net_avg_loss | -55.0010 |
| avg_hold_time_bars | 9.4590 |
| exposure | 0.4036 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — MBL/USDT P26_100

**Symbol:** MBL/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 420 |
| net_profit_factor | 0.2803 |
| net_win_rate | 0.3595 |
| gross_profit_factor | 0.5644 |
| gross_win_rate | 0.3690 |
| sharpe_ratio | -9.6281 |
| sortino_ratio | -3.7566 |
| max_drawdown | 0.9292 |
| cagr | -0.8513 |
| net_avg_win | 23.9317 |
| net_avg_loss | -47.9337 |
| avg_hold_time_bars | 12.1500 |
| exposure | 0.4218 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — AVAIL/USDT P34_89

**Symbol:** AVAIL/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 393 |
| net_profit_factor | 0.3246 |
| net_win_rate | 0.3817 |
| gross_profit_factor | 0.5986 |
| gross_win_rate | 0.4046 |
| sharpe_ratio | -8.5406 |
| sortino_ratio | -3.2103 |
| max_drawdown | 0.8988 |
| cagr | -0.8056 |
| net_avg_win | 28.6379 |
| net_avg_loss | -54.4651 |
| avg_hold_time_bars | 8.4097 |
| exposure | 0.2754 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

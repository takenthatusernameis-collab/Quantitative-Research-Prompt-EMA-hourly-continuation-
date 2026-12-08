# EMA Hourly Continuation — ADX/USDT P21_55

**Symbol:** ADX/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 417 |
| net_profit_factor | 0.4539 |
| net_win_rate | 0.4748 |
| gross_profit_factor | 1.0013 |
| gross_win_rate | 0.5012 |
| sharpe_ratio | -6.4556 |
| sortino_ratio | -2.5420 |
| max_drawdown | 0.8199 |
| cagr | -0.7070 |
| net_avg_win | 34.1712 |
| net_avg_loss | -68.0573 |
| avg_hold_time_bars | 6.3213 |
| exposure | 0.2197 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

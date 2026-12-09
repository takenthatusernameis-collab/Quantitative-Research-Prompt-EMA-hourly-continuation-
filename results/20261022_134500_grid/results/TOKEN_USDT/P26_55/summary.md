# EMA Hourly Continuation — TOKEN/USDT P26_55

**Symbol:** TOKEN/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 507 |
| net_profit_factor | 0.4539 |
| net_win_rate | 0.4536 |
| gross_profit_factor | 0.8675 |
| gross_win_rate | 0.4615 |
| sharpe_ratio | -7.5859 |
| sortino_ratio | -3.2588 |
| max_drawdown | 0.8931 |
| cagr | -0.8036 |
| net_avg_win | 32.2486 |
| net_avg_loss | -58.9927 |
| avg_hold_time_bars | 4.3807 |
| exposure | 0.1851 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

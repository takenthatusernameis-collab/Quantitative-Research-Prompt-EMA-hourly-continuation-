# EMA Hourly Continuation — CCD/USDT P34_89

**Symbol:** CCD/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 591 |
| net_profit_factor | 0.3461 |
| net_win_rate | 0.4129 |
| gross_profit_factor | 0.7895 |
| gross_win_rate | 0.4365 |
| sharpe_ratio | -6.3925 |
| sortino_ratio | -2.1655 |
| max_drawdown | 0.9368 |
| cagr | -0.6645 |
| net_avg_win | 20.3116 |
| net_avg_loss | -41.2677 |
| avg_hold_time_bars | 9.0745 |
| exposure | 0.2427 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
